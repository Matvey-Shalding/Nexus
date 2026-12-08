import { SettingsTabTitle } from '../SettingsTabTitle';
import { TabsContent } from '@/shared/ui/tabs';
import React from 'react';

interface Props {
	className?: string;
}
export const AITab: React.FC<Props> = ({}) => {
	return (
		<TabsContent value="ai">
			<SettingsTabTitle
				title="AI"
				subtitle="Manage AI assistant settings."
			/>
		</TabsContent>
	);
};
