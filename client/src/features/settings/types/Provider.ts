export interface IProvider {
	name: string;

	slug: string;

	description: string;

	icon_path: string;

	user_providers: ProviderItem[];

	requires_api_key: boolean;
	requires_base_url: boolean;
	requires_model_name: boolean;
}

interface ProviderItem {
	encrypted_api_key?: string;
	base_url?: string;
	model?: string;
	key_hint?: string;
}

export type GetProviderResponse = IProvider[];
