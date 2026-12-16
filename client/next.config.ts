import path from 'path';

const nextConfig = {
	reactCompiler: true,
	reactStrictMode: true,
	output: 'standalone',
	turbopack: {
		// Points to /home/mathew/projects/nexus
		root: path.resolve(__dirname),
	},
};

export default nextConfig;
