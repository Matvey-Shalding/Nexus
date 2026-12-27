import { z } from 'zod';

const baseSchema = z.object({
	api_key: z.string().trim().optional(),
	base_url: z.string().trim().optional(),
	default_model: z.string().trim().optional(),
});

export type TConnectProviderSchema = z.infer<typeof baseSchema>;

function isValidHttpUrl(value: string): boolean {
	try {
		const url = new URL(value);
		return url.protocol === 'http:' || url.protocol === 'https:';
	} catch {
		return false;
	}
}

export const connectProviderSchema = (
	requires_api_key: boolean,
	requires_base_url: boolean,
	requires_model_name: boolean,
) => {
	return baseSchema.superRefine((data, ctx) => {
		if (requires_api_key && !data.api_key) {
			ctx.addIssue({
				code: 'custom',
				message: 'API key is required for this provider',
				path: ['api_key'],
			});
		}

		if (requires_base_url && !data.base_url) {
			ctx.addIssue({
				code: 'custom',
				message: 'Base URL is required for this provider',
				path: ['base_url'],
			});
		} else if (data.base_url && !isValidHttpUrl(data.base_url)) {
			ctx.addIssue({
				code: 'custom',
				message: 'Enter a valid http:// or https:// URL',
				path: ['base_url'],
			});
		}

		if (requires_model_name && !data.default_model) {
			ctx.addIssue({
				code: 'custom',
				message: 'Model name is required for this provider',
				path: ['default_model'],
			});
		}
	});
};
