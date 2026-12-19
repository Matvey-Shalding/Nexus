import { Routes } from '@/shared/config';
import { redirect } from 'next/navigation';

export default function KanbanRedirectPage() {
	redirect(Routes.TASKS);
}
