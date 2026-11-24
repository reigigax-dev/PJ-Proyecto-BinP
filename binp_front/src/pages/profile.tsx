import { EmptyState } from "@/components/application/empty-state/empty-state";
import { Button } from "@/components/base/buttons/button";

import { type UserInterface, formatDate } from "@/services/hooks/user/context";
import { getMyUserInfo } from "@/services/hooks/user/profile-detail";
import { useState, useEffect } from "react";

export const Profile = () => {
    const [userInfo, setUserInfo] = useState<UserInterface | null>(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect (() => {
        const token = localStorage.getItem('token')
        getMyUserInfo(token)
            .then(setUserInfo)
            .catch((err) => setError(err.message))
            .finally(() => setLoading(false))
    },[]);

    return (
        <>
            {loading && <p>Cargando su información...</p>}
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

            {userInfo && (
                <div>
                    <p>{userInfo.first_names}</p>
                    <p>{userInfo.last_names}</p>
                    <p>{userInfo.email}</p>
                    <p>{userInfo.configuration}</p>
                    <p>
                        {userInfo.is_active === true ? (
                            <span>Activo</span>
                        ) : (
                            <span>No activo</span>
                        )}
                    </p>
                    <p>
                        {userInfo.is_staff === true ? (
                            <span>Administrador</span>
                        ) : (
                            <span>Sin Permisos de Administrador activo</span>
                        )}
                    </p>
                    <p>{formatDate(userInfo.last_login)}</p>
                    <p>{formatDate(userInfo.date_joined)}</p>
                </div>
            )}
        </>
    );
}