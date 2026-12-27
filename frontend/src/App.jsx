import {
    BrowserRouter,
    Routes,
    Route,
    Navigate
} from "react-router-dom";


import Layout from "./components/layout/Layout";


import Dashboard from "./pages/Dashboard";
import Tickets from "./pages/Tickets";
import TicketDetails from "./pages/TicketDetails";

import AIAnalysis from "./pages/AIAnalysis";
import Analytics from "./pages/Analytics";
import Maps from "./pages/Maps";
import Settings from "./pages/Settings";



function App() {


    return (

        <BrowserRouter>


            <Layout>


                <Routes>


                    <Route
                        path="/"
                        element={
                            <Navigate 
                                to="/dashboard"
                            />
                        }
                    />



                    <Route
                        path="/dashboard"
                        element={
                            <Dashboard />
                        }
                    />



                    <Route
                        path="/tickets"
                        element={
                            <Tickets />
                        }
                    />



                    <Route
                        path="/tickets/:ticket_id"
                        element={
                            <TicketDetails />
                        }
                    />



                    <Route
                        path="/ai-analysis"
                        element={
                            <AIAnalysis />
                        }
                    />



                    <Route
                        path="/analytics"
                        element={
                            <Analytics />
                        }
                    />



                    <Route
                        path="/maps"
                        element={
                            <Maps />
                        }
                    />



                    <Route
                        path="/settings"
                        element={
                            <Settings />
                        }
                    />


                </Routes>


            </Layout>


        </BrowserRouter>

    );

}


export default App;