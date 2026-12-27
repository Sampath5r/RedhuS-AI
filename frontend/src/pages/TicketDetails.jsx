import { useEffect, useState } from "react";

import {
    ArrowLeft,
    Ticket,
    AlertTriangle,
    Clock,
    Sparkles,
    Brain,
    CheckCircle2,
    ShieldCheck,
    Cpu,
    Users,
    XCircle
} from "lucide-react";

import {
    useParams,
    useNavigate
} from "react-router-dom";

import API from "../services/api";

import AIAnalysisCard
    from "../components/ai/AIAnalysisCard";

import PriorityCard
    from "../components/ai/PriorityCard";

import TeamCard
    from "../components/ai/TeamCard";


function TicketDetails() {

    const {
        ticket_id
    } = useParams();

    const navigate = useNavigate();

    const [ticket, setTicket] = useState(null);

    const [history, setHistory] = useState([]);

    const [loading, setLoading] = useState(true);


    // =================================================
    // LOAD TICKET
    // =================================================

    const loadTicket = async () => {

        try {

            setLoading(true);

            const ticketResponse = await API.get(
                `/tickets/${ticket_id}`
            );

            console.log(
                "Ticket Response:",
                ticketResponse.data
            );

            const ticketData =
                ticketResponse.data?.data;

            setTicket(
                ticketData || null
            );


            // -----------------------------------------
            // LOAD HISTORY
            // -----------------------------------------

            try {

                const historyResponse = await API.get(
                    `/tickets/${ticket_id}/history`
                );

                const historyData =
                    historyResponse.data?.data ||
                    historyResponse.data ||
                    [];

                setHistory(
                    Array.isArray(historyData)
                        ? historyData
                        : []
                );

            } catch (historyError) {

                console.log(
                    "History loading failed:",
                    historyError
                );

                setHistory([]);

            }

        } catch (error) {

            console.log(
                "Ticket details error:",
                error
            );

            setTicket(null);

        } finally {

            setLoading(false);

        }

    };


    // =================================================
    // LOAD ON PAGE OPEN
    // =================================================

    useEffect(() => {

        loadTicket();

    }, [ticket_id]);


    // =================================================
    // LOADING
    // =================================================

    if (loading) {

        return (

            <div className="
                min-h-[500px]
                flex
                items-center
                justify-center
            ">

                <div className="
                    text-center
                ">

                    <Sparkles
                        className="
                            mx-auto
                            mb-4
                            text-red-500
                            animate-pulse
                        "
                        size={36}
                    />

                    <p className="
                        text-gray-500
                        font-medium
                    ">

                        Loading AI Intelligence...

                    </p>

                </div>

            </div>

        );

    }


    // =================================================
    // NOT FOUND
    // =================================================

    if (!ticket) {

        return (

            <div className="
                p-10
                text-center
            ">

                <XCircle
                    className="
                        mx-auto
                        mb-4
                        text-red-500
                    "
                    size={42}
                />

                <h2 className="
                    text-xl
                    font-bold
                ">

                    Ticket not found

                </h2>

                <button

                    onClick={() =>
                        navigate("/tickets")
                    }

                    className="
                        mt-5
                        px-5
                        py-3
                        rounded-xl
                        bg-red-600
                        text-white
                        hover:bg-red-700
                        transition
                    "

                >

                    Back to Tickets

                </button>

            </div>

        );

    }


    // =================================================
    // PARSE AI SUMMARY SAFELY
    // =================================================

    const parseAISummary = () => {

        if (!ticket.ai_summary) {

            return {};

        }


        if (
            typeof ticket.ai_summary ===
            "object"
        ) {

            return ticket.ai_summary;

        }


        let raw =
            String(
                ticket.ai_summary
            ).trim();


        try {

            return JSON.parse(raw);

        } catch (error) {

            console.log(
                "Direct AI JSON parsing failed"
            );

        }


        // ---------------------------------------------
        // Remove markdown
        // ---------------------------------------------

        raw = raw
            .replace(
                /```json/gi,
                ""
            )
            .replace(
                /```/g,
                ""
            )
            .trim();


        // ---------------------------------------------
        // Remove JSON:
        // ---------------------------------------------

        raw = raw.replace(
            /^\s*JSON\s*:\s*/i,
            ""
        );


        try {

            return JSON.parse(raw);

        } catch (error) {

            console.log(
                "Cleaned AI JSON parsing failed"
            );

        }


        // ---------------------------------------------
        // Extract JSON object
        // ---------------------------------------------

        const start =
            raw.indexOf("{");

        const end =
            raw.lastIndexOf("}");


        if (
            start !== -1 &&
            end !== -1 &&
            end > start
        ) {

            try {

                return JSON.parse(
                    raw.substring(
                        start,
                        end + 1
                    )
                );

            } catch (error) {

                console.log(
                    "Embedded JSON parsing failed"
                );

            }

        }


        return {};

    };


    const aiData =
        parseAISummary();


    // =================================================
    // CONFIDENCE
    // =================================================

    let confidence =
        Number(
            aiData.confidence
        );


    if (
        Number.isNaN(confidence)
    ) {

        confidence = 0;

    }


    const confidencePercentage =
        confidence <= 1
            ? Math.round(
                confidence * 100
            )
            : Math.round(
                confidence
            );


    // =================================================
    // REASONING
    // =================================================

    const reasoning =
        aiData.reasoning &&
        typeof aiData.reasoning === "object"
            ? aiData.reasoning
            : {};


    // =================================================
    // AI DATA FALLBACKS
    // =================================================

    const issue =
        aiData.issue ||
        ticket.description;


    const category =
        aiData.category ||
        ticket.category ||
        "General";


    const priority =
        aiData.priority ||
        ticket.priority ||
        "MEDIUM";


    const assignedTeam =
        aiData.assigned_team ||
        ticket.assigned_team ||
        "IT Support";


    const troubleshootingSteps =
        Array.isArray(
            aiData.troubleshooting_steps
        )
            ? aiData.troubleshooting_steps
            : [];


    const resolution =
        aiData.resolution ||
        ticket.resolution ||
        "Follow the recommended troubleshooting steps and contact IT Support if the issue persists.";


    return (

        <div className="
            space-y-8
            pb-10
        ">


            {/* =================================================
                HEADER
            ================================================= */}

            <div className="
                flex
                items-center
                justify-between
                gap-4
            ">

                <div className="
                    flex
                    items-center
                    gap-4
                ">

                    <button

                        onClick={() =>
                            navigate("/tickets")
                        }

                        className="
                            p-3
                            rounded-xl
                            bg-gray-100
                            hover:bg-red-50
                            hover:text-red-600
                            transition
                        "

                    >

                        <ArrowLeft size={20} />

                    </button>


                    <div>

                        <div className="
                            flex
                            items-center
                            gap-3
                        ">

                            <h1 className="
                                text-3xl
                                font-bold
                            ">

                                {ticket.title}

                            </h1>


                            <span className="
                                px-3
                                py-1
                                rounded-full
                                text-xs
                                font-bold
                                bg-red-50
                                text-red-600
                            ">

                                AI ANALYZED

                            </span>

                        </div>


                        <p className="
                            text-gray-500
                            mt-1
                        ">

                            {ticket.ticket_id}

                        </p>

                    </div>

                </div>

            </div>


            {/* =================================================
                TICKET INFORMATION
            ================================================= */}

            <div className="
                bg-white
                rounded-3xl
                p-6
                border
                shadow-sm
            ">

                <div className="
                    flex
                    items-center
                    gap-3
                    mb-5
                ">

                    <Ticket
                        className="text-red-600"
                    />

                    <h2 className="
                        text-xl
                        font-bold
                    ">

                        Ticket Information

                    </h2>

                </div>


                <p className="
                    text-gray-600
                    leading-relaxed
                ">

                    {ticket.description}

                </p>


                <div className="
                    grid
                    grid-cols-2
                    md:grid-cols-4
                    gap-4
                    mt-6
                ">

                    <InfoCard
                        title="Priority"
                        value={ticket.priority}
                    />

                    <InfoCard
                        title="Status"
                        value={ticket.status}
                    />

                    <InfoCard
                        title="Category"
                        value={ticket.category}
                    />

                    <InfoCard
                        title="Team"
                        value={ticket.assigned_team}
                    />

                </div>

            </div>


            {/* =================================================
                AI DECISION ENGINE
            ================================================= */}

            <div>

                <div className="
                    flex
                    items-center
                    gap-3
                    mb-5
                ">

                    <Brain
                        className="text-red-600"
                        size={26}
                    />

                    <div>

                        <h2 className="
                            text-2xl
                            font-bold
                        ">

                            AI Decision Engine

                        </h2>

                        <p className="
                            text-sm
                            text-gray-500
                            mt-1
                        ">

                            Autonomous analysis powered by
                            GenAI and internal knowledge intelligence

                        </p>

                    </div>

                </div>


                <div className="
                    grid
                    md:grid-cols-2
                    gap-6
                ">


                    {/* AI ANALYSIS */}

                    <AIAnalysisCard
                        aiData={{
                            ...aiData,
                            issue,
                            category,
                            troubleshooting_steps:
                                troubleshootingSteps,
                            resolution
                        }}
                    />


                    {/* PRIORITY */}

                    <PriorityCard
                        priority={
                            ticket.priority ||
                            priority
                        }
                    />


                    {/* TEAM */}

                    <TeamCard
                        team={
                            ticket.assigned_team ||
                            assignedTeam
                        }
                    />

                </div>

            </div>


            {/* =================================================
                AI CONFIDENCE
            ================================================= */}

            <div className="
                bg-gradient-to-r
                from-red-50
                to-orange-50
                rounded-3xl
                p-6
                border
                border-red-100
            ">

                <div className="
                    flex
                    items-center
                    gap-3
                    mb-4
                ">

                    <Sparkles
                        className="text-red-600"
                    />

                    <div>

                        <h2 className="
                            text-xl
                            font-bold
                        ">

                            AI Confidence

                        </h2>

                        <p className="
                            text-sm
                            text-gray-500
                        ">

                            Confidence in the generated decision

                        </p>

                    </div>

                </div>


                <div className="
                    flex
                    items-center
                    justify-between
                    mb-3
                ">

                    <span className="
                        text-gray-600
                    ">

                        AI Decision Confidence

                    </span>


                    <span className="
                        text-2xl
                        font-bold
                        text-red-600
                    ">

                        {confidencePercentage}%

                    </span>

                </div>


                <div className="
                    w-full
                    h-3
                    bg-gray-200
                    rounded-full
                    overflow-hidden
                ">

                    <div

                        className="
                            h-full
                            bg-red-500
                            rounded-full
                            transition-all
                            duration-700
                        "

                        style={{
                            width: `${Math.min(
                                confidencePercentage,
                                100
                            )}%`
                        }}

                    />

                </div>

            </div>


            {/* =================================================
                WHY AI DECIDED THIS
            ================================================= */}

            <div className="
                bg-white
                rounded-3xl
                p-6
                border
                shadow-sm
            ">

                <div className="
                    flex
                    items-center
                    gap-3
                    mb-6
                ">

                    <ShieldCheck
                        className="text-purple-600"
                        size={25}
                    />

                    <div>

                        <h2 className="
                            text-xl
                            font-bold
                        ">

                            Why AI Decided This

                        </h2>

                        <p className="
                            text-sm
                            text-gray-500
                        ">

                            Transparent explanation of the
                            AI decision

                        </p>

                    </div>

                </div>


                <div className="
                    grid
                    md:grid-cols-2
                    gap-4
                ">


                    <ReasoningCard

                        icon={<Brain size={18} />}

                        title="Issue Understanding"

                        value={
                            reasoning.issue_understanding ||
                            `AI detected this issue as: ${issue}`
                        }

                    />


                    <ReasoningCard

                        icon={<Cpu size={18} />}

                        title="Category Reasoning"

                        value={
                            reasoning.category_reasoning ||
                            `The issue was classified under ${category}.`
                        }

                    />


                    <ReasoningCard

                        icon={<AlertTriangle size={18} />}

                        title="Priority Reasoning"

                        value={
                            reasoning.priority_reasoning ||
                            `The issue was assigned ${priority} priority based on its reported impact.`
                        }

                    />


                    <ReasoningCard

                        icon={<Users size={18} />}

                        title="Team Recommendation"

                        value={
                            reasoning.team_reasoning ||
                            `${assignedTeam} was recommended based on the detected issue.`
                        }

                    />


                    <ReasoningCard

                        icon={<CheckCircle2 size={18} />}

                        title="Resolution Reasoning"

                        value={
                            reasoning.resolution_reasoning ||
                            resolution
                        }

                        fullWidth

                    />

                </div>

            </div>


            {/* =================================================
                DUPLICATE DETECTION
            ================================================= */}

            {ticket.duplicate_ticket_id && (

                <div className="
                    bg-yellow-50
                    border
                    border-yellow-200
                    rounded-3xl
                    p-6
                    flex
                    gap-4
                    items-center
                ">

                    <AlertTriangle
                        className="
                            text-yellow-600
                        "
                    />

                    <div>

                        <h3 className="
                            font-bold
                        ">

                            Duplicate Ticket Detected

                        </h3>

                        <p className="
                            text-gray-600
                            mt-1
                        ">

                            Similar ticket:

                            {" "}

                            <span className="
                                font-semibold
                            ">

                                {ticket.duplicate_ticket_id}

                            </span>

                        </p>

                    </div>

                </div>

            )}


            {/* =================================================
                AI RESOLUTION
            ================================================= */}

            <div className="
                bg-green-50
                border
                border-green-200
                rounded-3xl
                p-6
            ">

                <div className="
                    flex
                    items-center
                    gap-3
                    mb-3
                ">

                    <CheckCircle2
                        className="
                            text-green-600
                        "
                    />

                    <h2 className="
                        text-xl
                        font-bold
                    ">

                        AI Resolution

                    </h2>

                </div>


                <p className="
                    text-gray-700
                    leading-relaxed
                ">

                    {resolution}

                </p>

            </div>


            {/* =================================================
                TICKET HISTORY
            ================================================= */}

            <div className="
                bg-white
                rounded-3xl
                p-6
                border
                shadow-sm
            ">

                <div className="
                    flex
                    items-center
                    gap-3
                    mb-5
                ">

                    <Clock
                        className="text-red-600"
                    />

                    <h2 className="
                        text-xl
                        font-bold
                    ">

                        Ticket History

                    </h2>

                </div>


                {history.length === 0 ? (

                    <p className="
                        text-gray-500
                    ">

                        No history available.

                    </p>

                ) : (

                    history.map(
                        (item, index) => (

                            <div

                                key={
                                    item.id ||
                                    index
                                }

                                className="
                                    border-l-2
                                    border-red-500
                                    pl-5
                                    mb-5
                                "

                            >

                                <p className="
                                    font-semibold
                                ">

                                    {
                                        item.action ||
                                        "Ticket Updated"
                                    }

                                </p>


                                <p className="
                                    text-sm
                                    text-gray-500
                                    mt-1
                                ">

                                    {
                                        item.created_at ||
                                        item.timestamp ||
                                        item.updated_at ||
                                        "-"
                                    }

                                </p>

                            </div>

                        )
                    )

                )}

            </div>

        </div>

    );

}


// =====================================================
// INFO CARD
// =====================================================

function InfoCard({
    title,
    value
}) {

    return (

        <div className="
            bg-gray-50
            rounded-2xl
            p-4
        ">

            <p className="
                text-xs
                text-gray-500
            ">

                {title}

            </p>


            <p className="
                font-bold
                mt-1
            ">

                {value || "-"}

            </p>

        </div>

    );

}


// =====================================================
// REASONING CARD
// =====================================================

function ReasoningCard({
    icon,
    title,
    value,
    fullWidth
}) {

    return (

        <div className={`
            bg-gray-50
            rounded-2xl
            p-5
            ${fullWidth ? "md:col-span-2" : ""}
        `}>

            <div className="
                flex
                items-center
                gap-2
                mb-2
                text-purple-600
            ">

                {icon}

                <p className="
                    text-sm
                    font-semibold
                    text-gray-500
                ">

                    {title}

                </p>

            </div>


            <p className="
                text-gray-700
                leading-relaxed
            ">

                {value || "-"}

            </p>

        </div>

    );

}


export default TicketDetails;