import { TopNavbar } from '@/features/sidebar';

export default function AppLayout({ children }: { children: React.ReactNode }) {
	return (
		<div className="bg-canvas flex min-h-svh w-full flex-col">
			<TopNavbar />
			<main className="flex min-h-0 flex-1 flex-col">{children}</main>
		</div>
	);
}
