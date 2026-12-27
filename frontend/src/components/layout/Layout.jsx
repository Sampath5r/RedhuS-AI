import Navbar from "./Navbar";
import Sidebar from "./Sidebar";


function Layout({ children }) {

    return (

        <div
            className="
                min-h-screen

                bg-slate-50
                text-slate-900

                dark:bg-slate-950
                dark:text-slate-100

                transition-colors
                duration-300
            "
        >

            {/* =================================================
                SIDEBAR
               ================================================= */}

            <Sidebar />


            {/* =================================================
                NAVBAR
               ================================================= */}

            <Navbar />


            {/* =================================================
                MAIN CONTENT
               ================================================= */}

            <main
                className="
                    md:ml-64

                    pt-24
                    px-4
                    pb-6

                    md:px-6

                    min-h-screen

                    bg-slate-50
                    dark:bg-slate-950

                    text-slate-900
                    dark:text-slate-100

                    transition-colors
                    duration-300
                "
            >

                {children}

            </main>

        </div>

    );

}


export default Layout;