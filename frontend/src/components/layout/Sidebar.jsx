import { NavLink } from "react-router-dom";

import {
    LayoutDashboard,
    Ticket,
    Bot,
    ChartNoAxesCombined,
    Map,
    Settings,
    CircleCheck
} from "lucide-react";



const menuItems = [

    {
        name: "Dashboard",
        path: "/dashboard",
        icon: LayoutDashboard
    },

    {
        name: "Tickets",
        path: "/tickets",
        icon: Ticket
    },

    {
        name: "AI Intelligence",
        path: "/ai-analysis",
        icon: Bot
    },

    {
        name: "Analytics",
        path: "/analytics",
        icon: ChartNoAxesCombined
    },

    {
        name: "Maps",
        path: "/maps",
        icon: Map
    },

    {
        name: "Settings",
        path: "/settings",
        icon: Settings
    }

];



function Sidebar() {

    return (

        <aside

            className="
                fixed

                left-0
                top-0

                h-screen
                w-64

                hidden
                md:flex

                flex-col

                bg-white
                dark:bg-slate-900

                border-r
                border-slate-200
                dark:border-slate-800

                p-6

                transition-colors
                duration-300

                z-40
            "

        >


            {/* =================================================
                BRAND
               ================================================= */}

            <div
                className="
                    mb-10
                "
            >

                <h1
                    className="
                        text-2xl

                        font-extrabold

                        text-red-600
                        dark:text-red-500
                    "
                >

                    RedhuS AI

                </h1>


                <p
                    className="
                        text-xs

                        text-slate-500
                        dark:text-slate-400

                        mt-1
                    "
                >

                    Intelligent Service Desk

                </p>

            </div>



            {/* =================================================
                MENU TITLE
               ================================================= */}

            <p
                className="
                    text-xs

                    uppercase

                    tracking-wider

                    text-slate-400
                    dark:text-slate-500

                    mb-4
                "
            >

                Menu

            </p>



            {/* =================================================
                NAVIGATION
               ================================================= */}

            <nav
                className="
                    flex
                    flex-col

                    gap-2
                "
            >

                {

                    menuItems.map(
                        (item) => {

                            const Icon =
                                item.icon;


                            return (

                                <NavLink

                                    key={
                                        item.name
                                    }

                                    to={
                                        item.path
                                    }

                                    className={
                                        ({ isActive }) =>

                                        `
                                            flex
                                            items-center
                                            gap-4

                                            px-4
                                            py-3

                                            rounded-xl

                                            font-medium

                                            transition-all
                                            duration-200

                                            ${
                                                isActive

                                                    ? `
                                                        bg-red-50
                                                        dark:bg-red-950/40

                                                        text-red-600
                                                        dark:text-red-400

                                                        shadow-sm
                                                    `

                                                    : `
                                                        text-slate-600
                                                        dark:text-slate-300

                                                        hover:bg-slate-50
                                                        dark:hover:bg-slate-800

                                                        hover:text-red-600
                                                        dark:hover:text-red-400
                                                    `
                                            }

                                        `
                                    }

                                >

                                    <Icon
                                        size={21}
                                    />


                                    <span>

                                        {
                                            item.name
                                        }

                                    </span>

                                </NavLink>

                            );

                        }
                    )

                }

            </nav>



            {/* =================================================
                AI STATUS
               ================================================= */}

            <div
                className="
                    mt-auto

                    bg-slate-50
                    dark:bg-slate-800/70

                    rounded-2xl

                    p-4

                    border
                    border-slate-200
                    dark:border-slate-700

                    transition-colors
                    duration-300
                "
            >

                <div
                    className="
                        flex
                        items-center
                        gap-2
                    "
                >

                    <CircleCheck
                        size={18}

                        className="
                            text-green-500
                        "
                    />


                    <span
                        className="
                            text-sm

                            font-semibold

                            text-slate-800
                            dark:text-slate-100
                        "
                    >

                        AI Engine Online

                    </span>

                </div>


                <p
                    className="
                        text-xs

                        text-slate-500
                        dark:text-slate-400

                        mt-2
                    "
                >

                    @RedhuS v2.0

                </p>

            </div>

        </aside>

    );

}



export default Sidebar;