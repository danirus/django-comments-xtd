import path from 'node:path';
import { fileURLToPath } from 'node:url';
import commonjs from '@rollup/plugin-commonjs';
import json from '@rollup/plugin-json';
import resolve from '@rollup/plugin-node-resolve';

import getBanner from './banner.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const output_file = path.resolve(
  __dirname, '../django_comments_xtd/static/django_comments_xtd/js/djcx.js'
)

export default {
  input: path.resolve(__dirname, 'src/index.js'),
  output: {
    format: 'es',
    file: output_file,
    banner: getBanner(),
    generatedCode: 'es2015',
  },
  plugins: [resolve(), json(), commonjs()]
};
