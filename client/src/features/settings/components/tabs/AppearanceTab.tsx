'use client';

import { SettingsTabTitle } from '../SettingsTabTitle';
import { Label } from '@/shared/ui/label';
import { Switch } from '@/shared/ui/switch';
import { useTheme } from '@teispace/next-themes';
import React, { useSyncExternalStore } from 'react';

const emptySubscribe = () => () => {};

export const AppearanceTab: React.FC = () => {
	const { theme, resolvedTheme, setTheme } = useTheme();
	const isMounted = useSyncExternalStore(
		emptySubscribe,
		() => true,
		() => false,
	);
	const isLight = isMounted && (theme === 'system' ? resolvedTheme : theme) === 'light';

	return (
		<section className="w-full">
			<SettingsTabTitle
				title="Appearance"
				subtitle="Customize the look and feel of your workspace."
			/>
			<div className="border-border-subtle bg-surface flex items-center justify-between gap-4 rounded-xl border p-5">
				<div className="space-y-0.5">
					<Label
						htmlFor="theme"
						className="text-text-primary text-sm font-medium"
					>
						Light mode
					</Label>
					<p className="text-text-muted text-sm">Switch between the dark workspace and light fallback theme.</p>
				</div>
				<Switch
					checked={isLight}
					disabled={!isMounted}
					onCheckedChange={checked => setTheme(checked ? 'light' : 'dark')}
					id="theme"
				/>
			</div>
		</section>
	);
};
