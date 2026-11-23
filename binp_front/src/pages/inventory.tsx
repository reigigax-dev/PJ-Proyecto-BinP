import { useEffect, useMemo, useState } from "react";
import { FilterLines, Plus, SearchLg, UploadCloud02, XCircle, SlashCircle01, CheckCircle, AlertCircle } from "@untitledui/icons";
import type { Key } from "react-aria-components";
import { EmptyState } from "@/components/application/empty-state/empty-state";
import { PaginationCardMinimal } from "@/components/application/pagination/pagination";
import { Table, TableCard } from "@/components/application/table/table";
import { TabList, Tabs } from "@/components/application/tabs/tabs";
import { Button } from "@/components/base/buttons/button";
import { Input } from "@/components/base/input/input";
import { getItems } from "@/services/hooks/item/items-list";
import { type ItemInterface, formatDate } from "@/services/hooks/item/context";
import { BadgeWithIcon } from "@/components/base/badges/badges";

const viewTabs = [
    { id: "all", label: "Todos" },
    { id: "active", label: "Activos" },
    { id: "archived", label: "Agotados" },
];

// Ajusta estos valores a los estados reales que devuelve tu API
const STATUS_BY_TAB: Record<string, string> = {
    active: "active",
    archived: "archived",
};

export const Inventory = () => {
    const [items, setItems] = useState<ItemInterface[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    const [selectedTab, setSelectedTab] = useState<Key>("all");
    const [search, setSearch] = useState("");

    useEffect(() => {
        getItems()
            .then(setItems)
            .catch((err) => setError(err.message))
            .finally(() => setLoading(false));
    }, []);

    // Filtra por pestaña y por texto de búsqueda
    const filteredItems = useMemo(() => {
        const query = search.trim().toLowerCase();

        return items.filter((item) => {
            const matchesTab =
                selectedTab === "all" ||
                String(item.status).toLowerCase() === STATUS_BY_TAB[String(selectedTab)];

            const matchesSearch =
                !query ||
                item.name.toLowerCase().includes(query) ||
                item.description?.toLowerCase().includes(query);

            return matchesTab && matchesSearch;
        });
    }, [items, selectedTab, search]);

    const hasNoItems = !loading && !error && items.length === 0;
    const hasNoResults = !loading && !error && items.length > 0 && filteredItems.length === 0;

    return (
        <TableCard.Root>
            <TableCard.Header
                title="Items del Inventario"
                badge={loading ? undefined : `${items.length} items`}
                description="Materiales que presentan todas las bodegas."
                contentTrailing={
                    <div className="flex gap-3">
                        <Button color="secondary" size="sm" iconLeading={UploadCloud02}>
                            Importar
                        </Button>
                        <Button size="sm" iconLeading={Plus}>
                            Agregar item
                        </Button>
                    </div>
                }
            />

            <div className="flex flex-wrap gap-3 border-b border-secondary px-4 py-3 max-md:flex-col md:px-6">
                <div className="flex min-w-0 flex-1 flex-wrap gap-3">
                    <Tabs selectedKey={selectedTab} onSelectionChange={setSelectedTab} className="w-auto">
                        <TabList size="sm" type="button-minimal" items={viewTabs} />
                    </Tabs>
                </div>
                <div className="flex shrink-0 items-center gap-3 max-md:w-full">
                    <Input
                        className="min-w-0 max-md:flex-1 md:w-70"
                        size="sm"
                        aria-label="Buscar"
                        placeholder="Buscar"
                        icon={SearchLg}
                        value={search}
                        onChange={setSearch}
                    />
                    <Button color="secondary" size="sm" iconLeading={FilterLines} className="max-md:hidden">
                        Filtros
                    </Button>
                    <Button aria-label="Filtros" color="secondary" size="sm" iconLeading={FilterLines} className="md:hidden" />
                </div>
            </div>

            {loading && <p className="px-6 py-20 text-center text-tertiary">Cargando items...</p>}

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

            {/* No hay ningún item registrado */}
            {hasNoItems && (
                <div className="flex items-center justify-center px-8 py-20">
                    <EmptyState size="sm">
                        <EmptyState.Header pattern="none">
                            <EmptyState.FeaturedIcon color="gray" theme="modern-neue" />
                        </EmptyState.Header>
                        <EmptyState.Content>
                            <EmptyState.Title>No se encontraron items</EmptyState.Title>
                            <EmptyState.Description>
                                Aún no hay items registrados en el inventario. Agrega el primero para comenzar.
                            </EmptyState.Description>
                        </EmptyState.Content>
                        <EmptyState.Footer>
                            <Button size="sm" iconLeading={Plus}>
                                Agregar item
                            </Button>
                        </EmptyState.Footer>
                    </EmptyState>
                </div>
            )}

            {/* Hay items, pero la búsqueda o pestaña no tiene coincidencias */}
            {hasNoResults && (
                <div className="flex items-center justify-center px-8 py-20">
                    <EmptyState size="sm">
                        <EmptyState.Header pattern="none">
                            <EmptyState.FeaturedIcon color="gray" theme="modern-neue" />
                        </EmptyState.Header>
                        <EmptyState.Content>
                            <EmptyState.Title>Sin resultados</EmptyState.Title>
                            <EmptyState.Description>
                                {search
                                    ? `Tu búsqueda "${search}" no coincide con ningún item.`
                                    : "No hay items en esta categoría."}
                            </EmptyState.Description>
                        </EmptyState.Content>
                        <EmptyState.Footer>
                            <Button
                                size="sm"
                                color="secondary"
                                onClick={() => {
                                    setSearch("");
                                    setSelectedTab("all");
                                }}
                            >
                                Limpiar búsqueda
                            </Button>
                        </EmptyState.Footer>
                    </EmptyState>
                </div>
            )}

            {filteredItems.length > 0 && (
                <>
                    <Table aria-label="Items del inventario">
                        <Table.Header>
                            <Table.Head id="id" label="ID" />
                            <Table.Head id="name" label="Nombre" isRowHeader />
                            <Table.Head id="description" label="Descripción" />
                            <Table.Head id="type" label="Tipo" />
                            <Table.Head id="condition" label="Condición" />
                            <Table.Head id="amount" label="Cantidad" />
                            <Table.Head id="status" label="Estado" />
                            <Table.Head id="date_registered" label="Fecha de registro" />
                        </Table.Header>

                        <Table.Body items={filteredItems}>
                            {(item) => (
                                <Table.Row id={item.id}>
                                    <Table.Cell>{item.id}</Table.Cell>
                                    <Table.Cell className="font-medium text-primary">{item.name}</Table.Cell>
                                    <Table.Cell>{item.description}</Table.Cell>
                                    <Table.Cell>{item.type}</Table.Cell>
                                    <Table.Cell>{item.condition}</Table.Cell>
                                    <Table.Cell>{item.amount}</Table.Cell>
                                    <Table.Cell>
                                        {item.status === "Disponible" ? (
                                            <BadgeWithIcon size="sm" color="success" iconLeading={CheckCircle} className="capitalize">
                                                {item.status}
                                            </BadgeWithIcon>
                                        ) : item.status === "En Prestamo" ? (
                                            <BadgeWithIcon size="sm" color="warning" iconLeading={AlertCircle} className="capitalize">
                                                {item.status}
                                            </BadgeWithIcon>
                                        ) : item.status === "Agotado" ? (
                                            <BadgeWithIcon size="sm" color="error" iconLeading={XCircle} className="capitalize">
                                                {item.status}
                                            </BadgeWithIcon>
                                        ) : (
                                            <BadgeWithIcon size="sm" color="gray" iconLeading={SlashCircle01} className="capitalize">
                                                {item.status}
                                            </BadgeWithIcon>
                                        )}
                                    </Table.Cell>
                                    <Table.Cell>{formatDate(item.date_registered)}</Table.Cell>
                                </Table.Row>
                            )}
                        </Table.Body>
                    </Table>

                    <PaginationCardMinimal align="right" />
                </>
            )}
        </TableCard.Root>
    );
};