export interface IProvider {
	name: string;

	id: number;

	description: string;

	icon_path: string;

	user_providers: ProviderItem[];

	requires_api_key: boolean;
	requires_base_url: boolean;
	requires_model_name: boolean;
}

export interface ProviderItem {
	encrypted_api_key?: string;
	base_url?: string;
	model?: string;
	key_hint?: string;
}

export type GetProviderResponse = IProvider[];

export interface ConnectProviderRequest {
	api_key?: string;
	base_url?: string;
	default_model?: string;
}
