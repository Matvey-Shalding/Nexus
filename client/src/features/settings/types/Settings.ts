export interface GetAISettingsResponse {
	ai_enabled: boolean;
	default_user_provider_id?: number;
}

export interface UpdateSettingsRequest {
	ai_enabled?: boolean;
	default_user_provider_id?: number;
}
