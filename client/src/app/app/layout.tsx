import { Sidebar } from '@/features/sidebar';
import { AppHeader } from '@/shared/components/AppHeader';
import { AppHeaderProvider } from '@/shared/components/AppHeaderContext';
import { SidebarInset, SidebarProvider } from '@/shared/ui/sidebar';

export default function AppLayout({ children }: { children: React.ReactNode }) {
	return (
		<SidebarProvider>
			<AppHeaderProvider>
				<Sidebar />
				<SidebarInset>
					<AppHeader />
					<div className="flex min-h-0 flex-1 flex-col">{children}</div>
				</SidebarInset>
			</AppHeaderProvider>
		</SidebarProvider>
	);
}
