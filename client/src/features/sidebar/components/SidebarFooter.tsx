'use client';

import { LogoutDialog } from './LogoutDialog';
import { UserDropdown } from './UserDropdown';
import { Routes } from '@/shared/config/routes';
import { SidebarFooter as Footer, SidebarMenu, useSidebar } from '@/shared/ui/sidebar';
import { useRouter, useSearchParams } from 'next/navigation';
import React, { Suspense, useEffect, useState } from 'react';

function TelegramConnectRedirect() {
	const searchParams = useSearchParams();
	const router = useRouter();
	const shouldConnectTelegram = searchParams.get('connect') === 'telegram';

	useEffect(() => {
		if (shouldConnectTelegram) {
			router.replace(Routes.SETTINGS_TELEGRAM);
		}
	}, [router, shouldConnectTelegram]);

	return null;
}

export const SidebarFooter: React.FC = () => {
	const { isMobile, open } = useSidebar();
	const [isDialogOpen, setIsDialogOpen] = useState(false);

	return (
		<Footer className="border-border-subtle border-t p-2.5">
			<Suspense fallback={null}>
				<TelegramConnectRedirect />
			</Suspense>
			<SidebarMenu>
				<UserDropdown
					open={open}
					isMobile={isMobile}
					setIsDialogOpen={setIsDialogOpen}
				/>
				<LogoutDialog
					isDialogOpen={isDialogOpen}
					setIsDialogOpen={setIsDialogOpen}
				/>
			</SidebarMenu>
		</Footer>
	);
};
