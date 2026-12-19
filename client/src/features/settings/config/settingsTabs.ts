import { Routes } from '@/shared/config/routes';
import { Cpu, Palette, Send, User } from 'lucide-react';

export const settingsTabs = [
	{
		value: 'profile',
		label: 'Profile',
		href: Routes.SETTINGS_PROFILE,
		icon: User,
	},
	{
		value: 'appearance',
		label: 'Appearance',
		href: Routes.SETTINGS_APPEARANCE,
		icon: Palette,
	},
	{
		value: 'ai',
		label: 'AI',
		href: Routes.SETTINGS_AI,
		icon: Cpu,
	},
	{
		value: 'telegram',
		label: 'Telegram',
		href: Routes.SETTINGS_TELEGRAM,
		icon: Send,
	},
] as const;

export type SettingsTabValue = (typeof settingsTabs)[number]['value'];
