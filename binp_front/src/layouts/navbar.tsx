import { Button } from "@/components/base/buttons/button";
import { HeaderNavigationBase } from "@/components/application/app-navigation/header-navigation";
import { Bell01, Settings01, LogOut02 } from "@untitledui/icons";
import { NavButton } from "@/components/application/app-navigation/base-components/nav-button";
// Funciones
import { AuthContext } from "@/services/auth/auth-context";
import { useContext } from "react";
import { ThemeToggle } from "./theme-toggle";
import { useLocation } from "react-router";


const items = [
    { label: "Inicio", href: "/home" },
    { label: "Inventario", href: "/inventory"},
    { label: "Prestamos", href: "/loan" },
    { label: "Perfil", href: "/profile" },
];


export const MainNavbar = () => {
    const { logout } = useContext(AuthContext)!;
    const { pathname } = useLocation();

    return (
    <HeaderNavigationBase
        activeUrl={pathname}
        items={items}
        actions={
            <>
                <div className="flex gap-0.5">
                    <ThemeToggle />
                    <NavButton icon={Settings01} label="Settings" href="/settings-01" tooltipPlacement="bottom" />
                    <div className="relative">
                        <NavButton icon={Bell01} label="Notifications" href="/notifications-01" tooltipPlacement="bottom" />
                        <div className="absolute -top-0.25 -right-0.25 flex size-3.5 items-center justify-center rounded-full bg-fg-error-primary text-[10px] font-bold text-white">
                            2
                        </div>
                    </div>
                </div>
                <Button iconTrailing={LogOut02} color="primary" size="sm" onClick={logout}>
                    Logout
                </Button>
            </>
        }
    />
)};