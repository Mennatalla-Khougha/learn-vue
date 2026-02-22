import { defineConfig } from 'vite';
import vue from '@vitejs/plugin-vue';
import path from 'path';
import frappeui from 'frappe-ui/vite';

export default defineConfig({
    plugins: [
        frappeui({
            source: '^/(app|login|api|assets|files)',
        }),
        vue(),
    ],
    resolve: {
        alias: {
            '@': path.resolve(__dirname, 'src'),
        },
    },
    server: {
        host: '0.0.0.0',
        port: 5173,
        proxy: {
            '^/(app|api|assets|files|private)': {
                target: 'http://127.0.0.1:8000',
                ws: true,
                changeOrigin: true,
            },
        },
    },
    build: {
        outDir: '../learn_vue/public/frontend',
        emptyOutDir: true,
        sourcemap: true,
        manifest: true,
    },
});
