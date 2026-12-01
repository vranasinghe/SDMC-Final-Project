import { getEnv } from '../lib/env.ts';
import { loadConfig, readFixtureArticles } from './load.ts';
import { buildContent } from './repositories.ts';
import type { Content } from './repositories.ts';

// Public entry point of the content layer (server/build time only).
//   import { getContent, getAllServices } from '@/config';
//   const services = getAllServices(getContent());

let content: Content | undefined;

/** Validated, derived site content for the current SDMC_ENV. Built once per process. */
export function getContent(): Content {
  if (!content) {
    const env = getEnv();
    const { config } = loadConfig();
    const fixtures = env.fixtures ? readFixtureArticles(undefined, config.articles.categories) : [];
    content = buildContent(config, env, fixtures);
  }
  return content;
}

export * from './repositories.ts';
export { allPages, getPage, resolveArticlePage, resolvePage, resolveServicePage } from './pages.ts';
export type { Crumb, PageKey, PageMeta } from './pages.ts';
export { ContentValidationError } from './load.ts';
export type { SdmcConfig, Article, Photo } from './schemas/index.ts';
