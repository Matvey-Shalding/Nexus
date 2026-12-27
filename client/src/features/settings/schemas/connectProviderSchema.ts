import z from 'zod/v3';

const baseSchema = z.object({
	api_key: z.string().optional(),
	base_url: z.string().url().optional(),
	default_model: z.string().optional(),
});

export type TConnectProviderSchema = z.infer<typeof baseSchema>;

export const connectProviderSchema = (
	requires_api_key: boolean,
	requires_base_url: boolean,
	requires_model_name: boolean,
) => {
	return baseSchema.superRefine((data, ctx) => {
		if (requires_api_key && !data.api_key?.trim()) {
			ctx.addIssue({
				code: z.ZodIssueCode.custom,
				message: 'Api key is required for this provider',
				path: ['api_key'],
			});
		}
		if (requires_base_url && !data.base_url?.trim()) {
			ctx.addIssue({
				code: z.ZodIssueCode.custom,
				message: 'Base url is required for this provider',
				path: ['base_url'],
			});
		}
		if (requires_model_name && !data.default_model?.trim()) {
			ctx.addIssue({
				code: z.ZodIssueCode.custom,
				message: 'Model name is required for this model',
				path: ['default_model'],
			});
		}
	});
};
