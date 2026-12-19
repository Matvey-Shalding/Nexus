import { Routes } from '@/shared/config/routes';
import { redirect } from 'next/navigation';

export default function SettingsIndexPage() {
	redirect(Routes.SETTINGS_PROFILE);
}
