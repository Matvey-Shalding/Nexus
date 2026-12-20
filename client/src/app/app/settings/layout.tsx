import React from 'react';

export default function SettingsLayout({ children }: { children: React.ReactNode }) {
	return <div className="mx-auto w-full max-w-4xl px-10 py-8">{children}</div>;
}
