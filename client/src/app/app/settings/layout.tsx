import { SettingsHeader } from '@/features/settings';
import React from 'react';

export default function SettingsLayout({ children }: { children: React.ReactNode }) {
	return (
		<div className="mx-auto w-full max-w-4xl px-6 py-8">
			<SettingsHeader />
			<div className="mt-8">{children}</div>
		</div>
	);
}
