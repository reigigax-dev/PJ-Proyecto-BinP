import { Table, TableCard } from "@/components/application/table/table";
import { EmptyState } from "@/components/application/empty-state/empty-state";
import { Button } from "@/components/base/buttons/button";

import { useState, useEffect, ReactNode } from "react";
import { formatDate, type LoanInterface } from "@/services/hooks/item/context";
import { getLoans } from "@/services/hooks/item/loan-list";

export const Loan = () => {
    const [loans, setLoans] = useState<LoanInterface[]>([]);
    const [loading, setLoaing] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        getLoans()
            .then(setLoans)
            .catch((err) => setError(err.message))
            .finally(() => setLoaing(false))
    },[]);

    const renderLoanItems = (items: LoanInterface["loan_items"]) => {
        if (!items || items.length === 0) {
            return <span className="text-tertiary">Sin items</span>;
        }

        const elementos: ReactNode[] = [];
        for (let i = 0; i < items.length; i++) {
            const item = items[i];
            // Ajusta las propiedades (item.name, item.quantity, etc.) según tu LoanInterface
            const texto =
                typeof item === "string"
                    ? item
                    : `${item.item_name ?? item.item_fk ?? "Item"}${item.item_amount ? ` (x${item.item_amount})` : ""}`;

            elementos.push(
                <li key={item.item_fk ?? i} className="text-sm">
                    {texto}
                </li>
            );
        }

        return <ul className="list-disc pl-4 space-y-1">{elementos}</ul>;
    };

    return (
        <TableCard.Root>
            <TableCard.Header
                title="Prestamos"
                badge={loading ? undefined : `${loans.length} loans`}
                description="Todos los prestamos realizados hasta la fecha de hoy.">
            </TableCard.Header>
            
            {loading && <p>Cargando registro de prestamos...</p>}
            {error && (
                <div className="flex items-center justify-center px-8 py-20">
                    <EmptyState size="sm">
                        <EmptyState.Header pattern="none">
                            <EmptyState.FeaturedIcon color="error" theme="modern-neue" />
                        </EmptyState.Header>
                        <EmptyState.Content>
                            <EmptyState.Title>No se pudieron cargar los items</EmptyState.Title>
                            <EmptyState.Description>{error}</EmptyState.Description>
                        </EmptyState.Content>
                        <EmptyState.Footer>
                            <Button size="sm" color="secondary" onClick={() => window.location.reload()}>
                                Reintentar
                            </Button>
                        </EmptyState.Footer>
                    </EmptyState>
                </div>
            )}

            {loans.length > 0 && (
                <>
                    <Table>
                        <Table.Header>
                            <Table.Head id="id" label="ID"></Table.Head>
                            <Table.Head id="user_fk" label="Realizado por"></Table.Head>
                            <Table.Head id="loan_motive" label="Motivo del Prestamo"></Table.Head>
                            <Table.Head id="borrower_fk" label="Enregado a"></Table.Head>
                            <Table.Head id="total_item_amount" label="Cantidad Total de Items"></Table.Head>
                            <Table.Head id="loan_items" label="Items Solicitados"></Table.Head>
                            <Table.Head id="loan_creation" label="Fecha de Creación"></Table.Head>
                        </Table.Header>
                        <Table.Body items={loans}>
                            {(loan) => (
                                <Table.Row id={loan.id}>
                                    <Table.Cell>{loan.id}</Table.Cell>
                                    <Table.Cell className="font-medium text-primary">{loan.user_fk}</Table.Cell>
                                    <Table.Cell>{loan.loan_motive}</Table.Cell>
                                    <Table.Cell className="font-medium text-primary">{loan.borrower_fk}</Table.Cell>
                                    <Table.Cell>{loan.total_item_amount}</Table.Cell>
                                    <Table.Cell>{renderLoanItems(loan.loan_items)}</Table.Cell>
                                    <Table.Cell>{formatDate(loan.loan_creation)}</Table.Cell>
                                </Table.Row>
                            )}
                        </Table.Body>
                    </Table>
                </>
            )}
        </TableCard.Root>
    );
}