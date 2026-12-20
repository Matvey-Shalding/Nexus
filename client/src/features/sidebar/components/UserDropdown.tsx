'use client';

import { UserInfo } from './UserInfo';
import { cn } from '@/lib/utils';
import { Routes } from '@/shared/config/routes';
import {
	DropdownMenu,
	DropdownMenuContent,
	DropdownMenuGroup,
	DropdownMenuItem,
	DropdownMenuLabel,
	DropdownMenuSeparator,
	DropdownMenuTrigger,
} from '@/shared/ui/dropdown-menu';
import { ChevronsUpDown, LogOut, Settings } from 'lucide-react';
import { useRouter } from 'next/navigation';
import React, { useState } from 'react';

interface Props {
	isMobile: boolean;
	open: boolean;
	setIsDialogOpen: React.Dispatch<React.SetStateAction<boolean>>;
}

export const UserDropdown: React.FC<Props> = ({ isMobile, setIsDialogOpen, open }) => {
	const [dropdownOpen, setDropdownOpen] = useState(false);
	const router = useRouter();
	const isCollapsed = !open && !isMobile;

	return (
		<DropdownMenu
			open={dropdownOpen}
			onOpenChange={setDropdownOpen}
		>
			<DropdownMenuTrigger
				className={cn(
					'hover:bg-surface-hover flex w-full items-center gap-3 rounded-lg p-3 transition-colors',
					isCollapsed && 'mx-auto size-11 justify-center p-0',
				)}
			>
				<UserInfo showDetails={!isCollapsed} />
				{!isCollapsed && (
					<ChevronsUpDown
						className={cn(
							'text-text-subtle ml-auto size-4 shrink-0 transition-transform duration-200',
							dropdownOpen && 'rotate-180',
						)}
					/>
				)}
			</DropdownMenuTrigger>
			<DropdownMenuContent
				className="min-w-60"
				side={isMobile ? 'bottom' : 'right'}
				align="end"
				sideOffset={8}
			>
				<DropdownMenuLabel className="p-0 font-normal">
					<UserInfo
						className="px-2.5 py-2"
						showDetails
					/>
				</DropdownMenuLabel>
				<DropdownMenuSeparator />
				<DropdownMenuGroup>
					<DropdownMenuItem
						className="py-2"
						onClick={() => router.push(Routes.SETTINGS_PROFILE)}
					>
						<Settings />
						<span>Settings</span>
					</DropdownMenuItem>
				</DropdownMenuGroup>
				<DropdownMenuSeparator />
				<DropdownMenuItem
					className="py-2"
					variant="destructive"
					onClick={() => setIsDialogOpen(true)}
				>
					<LogOut />
					<span>Log out</span>
				</DropdownMenuItem>
			</DropdownMenuContent>
		</DropdownMenu>
	);
};
