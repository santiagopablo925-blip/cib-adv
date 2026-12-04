# Mapa Fácil do CIB para Advogados

Página de vendas exportada com imagens responsivas, fontes locais e configuração para Netlify.

## Desenvolvimento

```sh
npm ci
npm run dev
```

## Build

```sh
npm run build
```

O build copia o aplicativo já exportado para `dist/`, preservando os mesmos URLs entre os preloads e as imagens renderizadas. O Netlify usa `netlify.toml` e os cabeçalhos de cache em `_headers`.

## Imagens

Os originais ficam em `__l5e/assets-v1/`. As variantes WebP com nomes baseados no conteúdo ficam em `__l5e/optimized/`. O adaptador legível está em `scripts/image-component.js` e seus metadados em `scripts/image-metadata.json`.

`scripts/optimize-images.py` documenta a geração e a integração no bundle original exportado; depende de Pillow e impede aplicar a transformação duas vezes. Uma nova exportação exige revisar os identificadores do bundle antes de executar o script. Não execute esse gerador sobre o bundle já otimizado.
