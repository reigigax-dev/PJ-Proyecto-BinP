import type { ReactNode } from "react";

interface PageHeaderProps {
    title: string;
    description?: string;
    actions?: ReactNode;
}

export const IndexHeader = ({title, description, actions}: PageHeaderProps) => (
    <div className="mb-8 flex flex-col gap-4 border-b border-secondary pb-5 md:flex-row md:items-end md:justify-between">
        <div className="flex flex-col gap-1">
            <h1 className="text-display-xs font-semibold text-primary">{title}</h1>
            {description && <p className="text-md text-tertiary">{description}</p>}
        </div>
        {actions && <div className="flex gap-3">{actions}</div>}
    </div>
)