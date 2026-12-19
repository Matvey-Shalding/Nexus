import { Routes } from '@/shared/config';
import { redirect } from 'next/navigation';

export default function DashboardRedirectPage() {
	redirect(Routes.TASKS);
}
