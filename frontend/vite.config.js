import vite from 'vite';
import react from '@vitejs/plugin-react';

export default {
  plugins: [react()],
  server: {
    port: 3000,
    host: '0.0.0.0',
  },
};
