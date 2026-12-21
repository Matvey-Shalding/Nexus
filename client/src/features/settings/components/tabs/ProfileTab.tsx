'use client';

import { useProfileForm } from '../../hooks/useProfileForm';
import { TEditProfileSchema } from '../../schemas/editProfileSchema';
import { SettingsTabTitle } from '../SettingsTabTitle';
import { useCurrentUser, useUpdateUser } from '@/features/auth';
import { ControlledInput } from '@/shared/components/ControlledInput';
import { Button } from '@/shared/ui/button';
import { FieldGroup } from '@/shared/ui/field';
import { InputGroupAddon } from '@/shared/ui/input-group';
import { Separator } from '@/shared/ui/separator';
import { AxiosError } from 'axios';
import { Mail, User } from 'lucide-react';
import React from 'react';
import { toast } from 'sonner';

export const ProfileTab: React.FC = () => {
	const { user, isPending } = useCurrentUser();
	const updateUser = useUpdateUser();
	const { control, handleSubmit, reset, setError, disabled, setIsSubmitting } = useProfileForm(user, isPending);

	const onSubmit = async (data: TEditProfileSchema) => {
		setIsSubmitting(true);

		toast.promise(updateUser(data), {
			loading: 'Updating your profile...',
			success: 'Profile updated successfully',
			error: (error: AxiosError) => {
				if (error.response?.status === 409) {
					setError('email', { message: 'User already exists' });
					return 'User already exists';
				}
				return 'Something went wrong. Please try again.';
			},
			finally: () => {
				setIsSubmitting(false);
			},
		});
	};

	return (
		<section className="w-full space-y-6">
			<SettingsTabTitle
				title="Profile"
				subtitle="Manage your personal information."
			/>
			<form
				className="border-border-subtle bg-surface flex flex-col rounded-xl border p-6"
				onSubmit={handleSubmit(onSubmit)}
			>
				<FieldGroup className="gap-6">
					<ControlledInput
						fieldName="name"
						control={control}
						label="Name"
						placeholder="John Doe"
						type="text"
					>
						<InputGroupAddon>
							<User className="size-4" />
						</InputGroupAddon>
					</ControlledInput>
					<ControlledInput
						fieldName="email"
						control={control}
						label="Email"
						type="email"
						placeholder="m@example.com"
					>
						<InputGroupAddon>
							<Mail className="size-4" />
						</InputGroupAddon>
					</ControlledInput>
				</FieldGroup>
				<Separator className="my-6" />
				<div className="flex items-center justify-end gap-3">
					<Button
						type="button"
						disabled={disabled}
						onClick={() => reset()}
						variant="secondary"
					>
						Discard changes
					</Button>
					<Button
						disabled={disabled}
						type="submit"
					>
						Save changes
					</Button>
				</div>
			</form>
		</section>
	);
};
