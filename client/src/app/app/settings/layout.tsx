import React from 'react';

export default function SettingsLayout({ children }: { children: React.ReactNode }) {
	return <div className="mx-auto w-full max-w-3xl px-6 py-8">{children}</div>;
}
