import {
    Database,
    FileText,
    Sparkles,
    ChevronDown,
    ChevronUp
} from "lucide-react";

import { useState } from "react";


function RAGContextCard({
    ragContext = []
}) {


    const [expanded, setExpanded] = useState({});


    // ============================================
    // Safety Check
    // ============================================

    if (!Array.isArray(ragContext) || ragContext.length === 0) {

        return (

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
                    mb-4
                ">

                    <Database
                        className="text-red-600"
                        size={22}
                    />

                    <div>

                        <h2 className="
                            text-xl
                            font-bold
                        ">

                            RAG Knowledge Context

                        </h2>

                        <p className="
                            text-sm
                            text-gray-500
                        ">

                            Knowledge retrieved by Vector RAG

                        </p>

                    </div>

                </div>


                <div className="
                    bg-gray-50
                    rounded-2xl
                    p-5
                    text-center
                ">

                    <FileText
                        className="
                            mx-auto
                            text-gray-400
                            mb-2
                        "
                        size={30}
                    />

                    <p className="
                        font-semibold
                        text-gray-600
                    ">

                        No RAG context available

                    </p>

                    <p className="
                        text-sm
                        text-gray-400
                        mt-1
                    ">

                        No knowledge documents were returned
                        for this ticket.

                    </p>

                </div>

            </div>

        );
    }


    // ============================================
    // Toggle Document
    // ============================================

    const toggleDocument = (index) => {

        setExpanded(
            previous => ({

                ...previous,

                [index]: !previous[index]

            })
        );

    };


    // ============================================
    // Render
    // ============================================

    return (

        <div className="
            bg-white
            rounded-3xl
            p-6
            border
            shadow-sm
        ">


            {/* ================================= */}
            {/* Header */}
            {/* ================================= */}

            <div className="
                flex
                items-center
                gap-3
                mb-6
            ">

                <div className="
                    p-3
                    rounded-xl
                    bg-red-50
                ">

                    <Database
                        className="text-red-600"
                        size={22}
                    />

                </div>


                <div>

                    <h2 className="
                        text-xl
                        font-bold
                    ">

                        RAG Knowledge Context

                    </h2>


                    <p className="
                        text-sm
                        text-gray-500
                    ">

                        Knowledge retrieved by Vector RAG

                    </p>

                </div>

            </div>


            {/* ================================= */}
            {/* Retrieval Summary */}
            {/* ================================= */}

            <div className="
                bg-red-50
                border
                border-red-100
                rounded-2xl
                p-4
                mb-6
                flex
                items-center
                gap-3
            ">

                <Sparkles
                    className="text-red-600"
                    size={20}
                />

                <div>

                    <p className="
                        font-semibold
                        text-gray-800
                    ">

                        {ragContext.length} knowledge document
                        {ragContext.length !== 1 ? "s" : ""} retrieved

                    </p>


                    <p className="
                        text-sm
                        text-gray-500
                    ">

                        Retrieved using Vector RAG similarity search

                    </p>

                </div>

            </div>


            {/* ================================= */}
            {/* Documents */}
            {/* ================================= */}

            <div className="space-y-4">


                {ragContext.map(
                    (document, index) => {


                        // --------------------------------
                        // Safety
                        // --------------------------------

                        if (!document) {
                            return null;
                        }


                        /*
                         * Support both:
                         *
                         * 1. New object format
                         *
                         * 2. Old string format
                         */

                        let title =
                            `Knowledge Document ${index + 1}`;

                        let source =
                            "Vector RAG";

                        let content = "";

                        let similarity = null;


                        if (
                            typeof document === "object"
                        ) {

                            title =
                                document.title ||
                                title;

                            source =
                                document.source ||
                                source;

                            content =
                                document.content ||
                                "";

                            similarity =
                                document.similarity;

                        }


                        else {

                            content =
                                String(document);

                        }


                        // --------------------------------
                        // Expand state
                        // --------------------------------

                        const isExpanded =
                            expanded[index] === true;


                        return (

                            <div
                                key={
                                    document.document_id ||
                                    index
                                }
                                className="
                                    border
                                    rounded-2xl
                                    overflow-hidden
                                "
                            >


                                {/* ========================= */}
                                {/* Document Header */}
                                {/* ========================= */}

                                <button

                                    type="button"

                                    onClick={() =>
                                        toggleDocument(index)
                                    }

                                    className="
                                        w-full
                                        flex
                                        items-center
                                        justify-between
                                        p-4
                                        text-left
                                        hover:bg-gray-50
                                        transition
                                    "
                                >

                                    <div className="
                                        flex
                                        items-center
                                        gap-3
                                    ">

                                        <div className="
                                            p-2
                                            rounded-lg
                                            bg-gray-100
                                        ">

                                            <FileText
                                                size={18}
                                                className="text-red-600"
                                            />

                                        </div>


                                        <div>

                                            <p className="
                                                font-semibold
                                                text-gray-800
                                            ">

                                                {title}

                                            </p>


                                            <p className="
                                                text-xs
                                                text-gray-500
                                                mt-1
                                            ">

                                                {source}

                                            </p>

                                        </div>

                                    </div>


                                    <div className="
                                        flex
                                        items-center
                                        gap-3
                                    ">


                                        {similarity !== null && (

                                            <span className="
                                                hidden
                                                md:inline-block
                                                text-xs
                                                bg-gray-100
                                                px-3
                                                py-1
                                                rounded-full
                                                text-gray-600
                                            ">

                                                Distance:{" "}
                                                {Number(similarity).toFixed(3)}

                                            </span>

                                        )}


                                        {isExpanded ? (

                                            <ChevronUp
                                                size={20}
                                                className="text-gray-500"
                                            />

                                        ) : (

                                            <ChevronDown
                                                size={20}
                                                className="text-gray-500"
                                            />

                                        )}

                                    </div>

                                </button>


                                {/* ========================= */}
                                {/* Document Content */}
                                {/* ========================= */}

                                {isExpanded && (

                                    <div className="
                                        border-t
                                        bg-gray-50
                                        p-5
                                    ">

                                        <p className="
                                            text-xs
                                            font-semibold
                                            text-gray-500
                                            uppercase
                                            tracking-wide
                                            mb-3
                                        ">

                                            Knowledge Content

                                        </p>


                                        <div className="
                                            bg-white
                                            rounded-xl
                                            p-4
                                            border
                                        ">

                                            <pre className="
                                                whitespace-pre-wrap
                                                break-words
                                                text-sm
                                                text-gray-700
                                                font-sans
                                                leading-6
                                            ">

                                                {content}

                                            </pre>

                                        </div>

                                    </div>

                                )}

                            </div>

                        );

                    }

                )}

            </div>


        </div>

    );

}


export default RAGContextCard;