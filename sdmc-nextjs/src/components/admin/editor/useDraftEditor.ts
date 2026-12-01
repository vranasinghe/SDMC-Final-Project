'use client';

import { useRouter } from 'next/navigation';
import { useCallback, useEffect, useMemo, useState, useTransition } from 'react';
import type { ContentStatus } from '@/generated/prisma/enums';
import type { SaveResult } from '@/server/content/common';
import type { OpResult } from '@/server/publishing/engine';
import { draftKey } from './keys';

// State machine shared by every content editor:
//   draft (form) → Save draft (versioned) → Publish (immutable revision) → Unpublish / Archive.
// The server decides everything; this hook keeps the form, the version and the messages.

export type PublishType = 'SERVICE' | 'INDUSTRY' | 'CONSULTANT' | 'ARTICLE' | 'FAQ';
export type LifecycleOp = 'publish' | 'unpublish' | 'archive' | 'unarchive';

export interface Notice {
  tone: 'success' | 'error' | 'info';
  title: string;
  text?: string;
  conflict?: boolean;
  errors?: Array<{ key: string; message: string }>;
}

export interface EditorConfig<D> {
  type: PublishType;
  noun: string;
  basePath: string;
  id: string | null;
  version: number;
  status: ContentStatus;
  hasUnpublishedChanges: boolean;
  publishedAt: string | null;
  initialDraft: D;
  initialNotice?: Notice | null;
  save: (id: string | null, version: number | null, draft: D) => Promise<SaveResult>;
  lifecycle: (type: PublishType, op: LifecycleOp, id: string, version: number) => Promise<OpResult>;
}

const OP_DONE: Record<LifecycleOp, (noun: string, r: Extract<OpResult, { ok: true }>) => Notice> = {
  publish: (noun, r) => ({ tone: 'success', title: 'Published', text: `The website now shows this ${noun} (revision ${r.revisionNumber}).` }),
  unpublish: (noun) => ({ tone: 'info', title: 'Removed from the website', text: `The ${noun} is a draft again. Its content and revisions are kept.` }),
  archive: (noun) => ({ tone: 'info', title: 'Archived', text: `The ${noun} is off the website and hidden from the default list. Restore it at any time.` }),
  unarchive: (noun) => ({ tone: 'info', title: 'Restored from the archive', text: `The ${noun} is a draft. Publish it to show it on the website again.` }),
};

export function useDraftEditor<D>(config: EditorConfig<D>) {
  const router = useRouter();
  const [draft, setDraft] = useState<D>(config.initialDraft);
  const [saved, setSaved] = useState(() => JSON.stringify(config.initialDraft));
  const [id, setId] = useState(config.id);
  const [version, setVersion] = useState(config.version);
  const [status, setStatus] = useState(config.status);
  const [unpublished, setUnpublished] = useState(config.hasUnpublishedChanges);
  const [publishedAt, setPublishedAt] = useState(config.publishedAt);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [notice, setNotice] = useState<Notice | null>(config.initialNotice ?? null);
  const [pending, startTransition] = useTransition();

  const dirty = useMemo(() => JSON.stringify(draft) !== saved, [draft, saved]);

  // Leaving with unsaved edits asks first (browser dialog).
  useEffect(() => {
    if (!dirty) return;
    const onLeave = (e: BeforeUnloadEvent) => { e.preventDefault(); };
    window.addEventListener('beforeunload', onLeave);
    return () => window.removeEventListener('beforeunload', onLeave);
  }, [dirty]);

  const set = useCallback(<K extends keyof D>(key: K, value: D[K]) => {
    setDraft((d) => ({ ...d, [key]: value }));
  }, []);

  const fail = useCallback((r: { message: string; errors?: Record<string, string>; conflict?: boolean }, title: string) => {
    const mapped = Object.fromEntries(Object.entries(r.errors ?? {}).map(([k, v]) => [draftKey(k), v]));
    setErrors(mapped);
    setNotice({ tone: 'error', title, text: r.message, conflict: r.conflict, errors: Object.entries(mapped).map(([key, message]) => ({ key, message })) });
    requestAnimationFrame(() => document.getElementById('editor-notice')?.focus());
  }, []);

  /** Saves the form. Returns the new version, or null when it failed. */
  const persist = useCallback(async (): Promise<{ id: string; version: number } | null> => {
    const result = await config.save(id, id ? version : null, draft);
    if (!result.ok) { fail(result, 'The draft was not saved'); return null; }
    setErrors({});
    setSaved(JSON.stringify(draft));
    setVersion(result.version);
    if (result.hasUnpublishedChanges !== undefined) setUnpublished(result.hasUnpublishedChanges);
    if (!id) {
      setId(result.id);
      router.replace(`${config.basePath}/${result.id}?created=1`);
    }
    return { id: result.id, version: result.version };
  }, [config, draft, fail, id, router, version]);

  const saveDraft = useCallback(() => {
    startTransition(async () => {
      const r = await persist();
      if (r && id) setNotice({ tone: 'success', title: 'Draft saved', text: status === 'PUBLISHED' ? 'The website still shows the published version until you publish again.' : 'Drafts are not visible on the website.' });
    });
  }, [id, persist, status]);

  const run = useCallback((op: LifecycleOp) => {
    startTransition(async () => {
      let target = id ? { id, version } : null;
      if (op === 'publish' && (dirty || !target)) target = await persist();
      if (!target) return;
      const r = await config.lifecycle(config.type, op, target.id, target.version);
      if (!r.ok) { fail(r, op === 'publish' ? 'Not published' : 'That did not work'); return; }
      setErrors({});
      setVersion(r.version);
      setStatus(op === 'publish' ? 'PUBLISHED' : op === 'archive' ? 'ARCHIVED' : 'DRAFT');
      setUnpublished(op !== 'publish');
      if (op === 'publish') setPublishedAt(new Date().toISOString());
      setNotice(OP_DONE[op](config.noun, r));
      router.refresh();
    });
  }, [config, dirty, fail, id, persist, router, version]);

  return { draft, set, setDraft, errors, notice, setNotice, pending, dirty, id, version, status, unpublished, publishedAt, saveDraft, run };
}

export type DraftEditor<D> = ReturnType<typeof useDraftEditor<D>>;
