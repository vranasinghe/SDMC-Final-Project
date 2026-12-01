/**
 * Decorative template image (shapes, dots, lines): empty alt, fixed intrinsic size, optional lazy
 * loading — exactly as written in the static templates.
 */
export function DecorImage({ src, width, height, lazy = true }: { src: string; width: number; height: number; lazy?: boolean }) {
  return <img src={src} alt="" width={width} height={height} loading={lazy ? 'lazy' : undefined} />;
}
