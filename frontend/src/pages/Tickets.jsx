import { useEffect, useState } from "react";

import {
    Search,
    RefreshCcw,
    Plus,
    Ticket
} from "lucide-react";

import API from "../services/api";

import Modal from "../components/ui/Modal";

import { useNavigate } from "react-router-dom";


function Tickets() {

    const [tickets, setTickets] = useState([]);

    const [loading, setLoading] = useState(true);

    const [search, setSearch] = useState("");

    const navigate = useNavigate();


    // =================================
    // Modal States
    // =================================

    const [showModal, setShowModal] = useState(false);

    const [title, setTitle] = useState("");

    const [description, setDescription] = useState("");

    const [creating, setCreating] = useState(false);

    const [error, setError] = useState("");


    // =================================
    // Load Tickets
    // =================================

    const loadTickets = async () => {

        try {

            setLoading(true);

            const response = await API.get(
                "/tickets"
            );

            setTickets(
                response.data.data || []
            );

        }

        catch (err) {

            console.log(
                "Loading tickets failed",
                err
            );

        }

        finally {

            setLoading(false);

        }

    };


    useEffect(() => {

        loadTickets();

    }, []);


    // =================================
    // Create Ticket
    // =================================

    const createTicket = async () => {

        if (
            !title.trim() ||
            !description.trim()
        ) {

            setError(
                "Please enter title and description"
            );

            return;

        }


        try {

            setCreating(true);

            setError("");


            const response = await API.post(

                "/tickets/create",

                {

                    title: title,

                    description: description,

                    created_by: "User"

                }

            );


            console.log(
                "Ticket Created:",
                response.data
            );


            setTitle("");

            setDescription("");

            setShowModal(false);


            await loadTickets();

        }

        catch (error) {

            console.log(
                "Ticket creation error",
                error
            );

            setError(
                "Ticket creation failed"
            );

        }

        finally {

            setCreating(false);

        }

    };


    // =================================
    // Search Filter
    // =================================

    const filteredTickets = tickets.filter(

        ticket =>

            ticket.title
                ?.toLowerCase()
                .includes(
                    search.toLowerCase()
                )

    );


    return (

        <div className="w-full">


            {/* =================================================
                PAGE HEADER
               ================================================= */}

            <div
                className="
                    flex
                    flex-col
                    gap-5

                    sm:flex-row
                    sm:items-center
                    sm:justify-between

                    mb-8
                "
            >

                {/* Heading */}

                <div>

                    <h1
                        className="
                            text-3xl
                            md:text-4xl

                            font-bold

                            text-slate-900
                            dark:text-white
                        "
                    >

                        Tickets

                    </h1>


                    <p
                        className="
                            text-sm
                            md:text-base

                            text-slate-500
                            dark:text-slate-400

                            mt-2
                        "
                    >

                        Manage AI analyzed support tickets

                    </p>

                </div>


                {/* Create Ticket */}

                <button
                    type="button"

                    onClick={() => {

                        setError("");

                        setShowModal(true);

                    }}

                    className="
                        w-full
                        sm:w-auto

                        flex
                        items-center
                        justify-center
                        gap-2

                        bg-red-600
                        hover:bg-red-700

                        text-white

                        px-5
                        py-3

                        rounded-2xl

                        font-semibold

                        shadow-sm
                        shadow-red-500/20

                        transition-all
                        duration-200

                        hover:shadow-md
                    "
                >

                    <Plus size={18} />

                    Create Ticket

                </button>

            </div>


            {/* =================================================
                SEARCH
               ================================================= */}

            <div
                className="
                    flex
                    gap-3

                    mb-6
                "
            >

                {/* Search Input */}

                <div
                    className="
                        flex
                        items-center
                        gap-3

                        bg-white
                        dark:bg-slate-900

                        border
                        border-slate-200
                        dark:border-slate-700

                        rounded-2xl

                        px-4

                        flex-1

                        shadow-sm

                        transition-colors
                    "
                >

                    <Search
                        size={20}
                        className="
                            text-slate-400
                            dark:text-slate-500
                            flex-shrink-0
                        "
                    />


                    <input
                        value={search}

                        onChange={(e) =>
                            setSearch(
                                e.target.value
                            )
                        }

                        placeholder="Search tickets..."

                        className="
                            outline-none

                            w-full

                            py-3

                            bg-transparent

                            text-slate-900
                            dark:text-white

                            placeholder:text-slate-400
                            dark:placeholder:text-slate-500
                        "
                    />

                </div>


                {/* Refresh */}

                <button
                    type="button"

                    onClick={loadTickets}

                    className="
                        flex
                        items-center
                        justify-center

                        bg-white
                        dark:bg-slate-900

                        border
                        border-slate-200
                        dark:border-slate-700

                        rounded-2xl

                        px-4

                        text-slate-600
                        dark:text-slate-300

                        hover:bg-slate-50
                        dark:hover:bg-slate-800

                        hover:text-red-600

                        transition

                        shadow-sm
                    "
                    aria-label="Refresh tickets"
                >

                    <RefreshCcw size={20} />

                </button>

            </div>


            {/* =================================================
                TICKET LIST
               ================================================= */}

            {

                loading

                    ? (

                        <div
                            className="
                                rounded-3xl

                                bg-white
                                dark:bg-slate-900

                                border
                                border-slate-200
                                dark:border-slate-800

                                p-10

                                text-center
                            "
                        >

                            <p
                                className="
                                    text-slate-500
                                    dark:text-slate-400
                                "
                            >

                                Loading tickets...

                            </p>

                        </div>

                    )

                    : (

                        <div
                            className="
                                grid
                                gap-5
                            "
                        >

                            {

                                filteredTickets.length === 0

                                    ? (

                                        <div
                                            className="
                                                rounded-3xl

                                                bg-white
                                                dark:bg-slate-900

                                                border
                                                border-slate-200
                                                dark:border-slate-800

                                                p-10

                                                text-center
                                            "
                                        >

                                            <Ticket
                                                size={32}
                                                className="
                                                    mx-auto
                                                    mb-3

                                                    text-slate-400
                                                    dark:text-slate-500
                                                "
                                            />


                                            <p
                                                className="
                                                    font-semibold

                                                    text-slate-700
                                                    dark:text-slate-200
                                                "
                                            >

                                                No tickets found

                                            </p>


                                            <p
                                                className="
                                                    text-sm

                                                    text-slate-500
                                                    dark:text-slate-400

                                                    mt-1
                                                "
                                            >

                                                Try a different search term.

                                            </p>

                                        </div>

                                    )

                                    : (

                                        filteredTickets.map(

                                            ticket => (

                                                <div
                                                    key={
                                                        ticket.ticket_id
                                                    }

                                                    onClick={() =>
                                                        navigate(
                                                            `/tickets/${ticket.ticket_id}`
                                                        )
                                                    }

                                                    className="
                                                        bg-white
                                                        dark:bg-slate-900

                                                        rounded-3xl

                                                        p-5
                                                        md:p-6

                                                        shadow-sm

                                                        border
                                                        border-slate-200
                                                        dark:border-slate-800

                                                        hover:shadow-md

                                                        hover:border-red-300
                                                        dark:hover:border-red-700

                                                        cursor-pointer

                                                        transition-all
                                                        duration-200
                                                    "
                                                >

                                                    {/* Ticket Main */}

                                                    <div
                                                        className="
                                                            flex
                                                            gap-4
                                                        "
                                                    >

                                                        {/* Icon */}

                                                        <div
                                                            className="
                                                                flex-shrink-0

                                                                bg-red-50
                                                                dark:bg-red-950/40

                                                                text-red-600
                                                                dark:text-red-400

                                                                p-3

                                                                rounded-2xl
                                                            "
                                                        >

                                                            <Ticket
                                                                size={21}
                                                            />

                                                        </div>


                                                        {/* Content */}

                                                        <div
                                                            className="
                                                                min-w-0
                                                                flex-1
                                                            "
                                                        >

                                                            <h2
                                                                className="
                                                                    font-bold
                                                                    text-lg

                                                                    text-slate-900
                                                                    dark:text-white

                                                                    break-words
                                                                "
                                                            >

                                                                {
                                                                    ticket.title
                                                                }

                                                            </h2>


                                                            <p
                                                                className="
                                                                    text-sm

                                                                    text-slate-500
                                                                    dark:text-slate-400

                                                                    mt-1

                                                                    leading-6
                                                                "
                                                            >

                                                                {
                                                                    ticket.description
                                                                }

                                                            </p>

                                                        </div>

                                                    </div>


                                                    {/* Ticket Metadata */}

                                                    <div
                                                        className="
                                                            flex
                                                            flex-wrap
                                                            gap-3

                                                            mt-5
                                                        "
                                                    >

                                                        <span
                                                            className="
                                                                px-3
                                                                py-1

                                                                rounded-full

                                                                text-xs
                                                                font-medium

                                                                bg-red-50
                                                                dark:bg-red-950/40

                                                                text-red-600
                                                                dark:text-red-400
                                                            "
                                                        >

                                                            {
                                                                ticket.priority
                                                            }

                                                        </span>


                                                        <span
                                                            className="
                                                                px-3
                                                                py-1

                                                                rounded-full

                                                                text-xs
                                                                font-medium

                                                                bg-slate-100
                                                                dark:bg-slate-800

                                                                text-slate-600
                                                                dark:text-slate-300
                                                            "
                                                        >

                                                            {
                                                                ticket.status
                                                            }

                                                        </span>


                                                        {ticket.assigned_team && (

                                                            <span
                                                                className="
                                                                    px-3
                                                                    py-1

                                                                    rounded-full

                                                                    text-xs
                                                                    font-medium

                                                                    bg-slate-100
                                                                    dark:bg-slate-800

                                                                    text-slate-600
                                                                    dark:text-slate-300
                                                                "
                                                            >

                                                                {
                                                                    ticket.assigned_team
                                                                }

                                                            </span>

                                                        )}

                                                    </div>

                                                </div>

                                            )

                                        )

                                    )

                            }

                        </div>

                    )

            }


            {/* =================================================
                CREATE TICKET MODAL
               ================================================= */}

            {

                showModal && (

                    <Modal>

                        <div
                            className="
                                text-slate-900
                                dark:text-white
                            "
                        >

                            <h2
                                className="
                                    text-2xl
                                    font-bold
                                    mb-6
                                "
                            >

                                Create New Ticket

                            </h2>


                            {

                                error && (

                                    <p
                                        className="
                                            text-red-600
                                            dark:text-red-400

                                            text-sm

                                            mb-4
                                        "
                                    >

                                        {error}

                                    </p>

                                )

                            }


                            <input
                                value={title}

                                onChange={(e) =>
                                    setTitle(
                                        e.target.value
                                    )
                                }

                                placeholder="Ticket title"

                                className="
                                    w-full

                                    border
                                    border-slate-200
                                    dark:border-slate-700

                                    rounded-xl

                                    px-4
                                    py-3

                                    mb-4

                                    outline-none

                                    bg-white
                                    dark:bg-slate-800

                                    text-slate-900
                                    dark:text-white

                                    placeholder:text-slate-400
                                    dark:placeholder:text-slate-500

                                    focus:border-red-500
                                    focus:ring-2
                                    focus:ring-red-500/20
                                "
                            />


                            <textarea
                                value={description}

                                onChange={(e) =>
                                    setDescription(
                                        e.target.value
                                    )
                                }

                                placeholder="Describe your issue"

                                rows="5"

                                className="
                                    w-full

                                    border
                                    border-slate-200
                                    dark:border-slate-700

                                    rounded-xl

                                    px-4
                                    py-3

                                    mb-6

                                    outline-none

                                    bg-white
                                    dark:bg-slate-800

                                    text-slate-900
                                    dark:text-white

                                    placeholder:text-slate-400
                                    dark:placeholder:text-slate-500

                                    focus:border-red-500
                                    focus:ring-2
                                    focus:ring-red-500/20
                                "
                            />


                            <button
                                type="button"

                                onClick={createTicket}

                                disabled={creating}

                                className="
                                    w-full

                                    bg-red-600
                                    hover:bg-red-700

                                    text-white

                                    py-3

                                    rounded-xl

                                    font-semibold

                                    transition

                                    disabled:opacity-50
                                    disabled:cursor-not-allowed
                                "
                            >

                                {

                                    creating

                                        ? "AI Analyzing..."

                                        : "Create Ticket"

                                }

                            </button>

                        </div>

                    </Modal>

                )

            }

        </div>

    );

}


export default Tickets;