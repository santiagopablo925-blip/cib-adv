// Shared rendering adapter for this repository's exported React bundle.
// Dimensions reserve layout space before decoding; sources are content hashed.
function __cibOptimizedImage(props) {
  const info = __cibImageMetadata[props.src] || __cibImageMetadata[decodeURI(props.src || "")];
  if (!info) {
    if (props.alt === 'Formas de pagamento') return g.jsx('img', {...props, width: 230, height: 29, decoding: 'async'});
    if (props.src && props.src.startsWith('data:image/svg+xml')) return g.jsx('img', {...props, width: 32, height: 32});
    return g.jsx('img', props);
  }
  const hero = props.alt === 'Mockup do Mapa Fácil do CIB para Advogados' && props.loading !== 'lazy';
  const variants = info.variants;
  const className = props.className || '';
  let sizes = '(max-width: 767px) calc(100vw - 40px), 600px';
  const maxWidth = className.match(/max-w-\[(\d+)px\]/);
  if (maxWidth) sizes = `(max-width: 767px) min(calc(100vw - 40px), ${maxWidth[1]}px), ${maxWidth[1]}px`;
  if (props.src.includes('/carrocel/')) sizes = '(max-width: 639px) calc(95vw - 70px), (max-width: 767px) 70vw, (max-width: 1023px) 55vw, 40vw';
  if (props.src.includes('avatars')) sizes = '220px';
  if (props.src.includes('icon-')) sizes = '24px';
  if (props.src.includes('step-')) sizes = '80px';
  const attributes = {
    ...props,
    src: variants[variants.length - 1].url,
    width: info.width,
    height: info.height,
    decoding: 'async',
    loading: hero ? 'eager' : (props.loading || 'lazy')
  };
  if (variants.length > 1) {
    attributes.srcSet = variants.map(v => `${v.url} ${v.width}w`).join(', ');
    attributes.sizes = hero ? '(max-width: 767px) calc(100vw - 40px), 600px' : sizes;
  }
  if (hero) attributes.fetchPriority = 'high';
  return g.jsx('img', attributes);
}
