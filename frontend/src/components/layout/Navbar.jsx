import {
    Bell,
    Moon,
    Sun,
    UserCircle,
    Check,
    CheckCheck,
    User,
    Mail,
    Shield
} from "lucide-react";

import {
    useEffect,
    useRef,
    useState
} from "react";

import Toggle from "../ui/Toggle";

import API from "../../services/api";



/* =====================================================
   INITIAL THEME
   ===================================================== */

const getInitialDarkMode = () => {

    const savedTheme =
        localStorage.getItem("redhus-theme");


    const isDark =
        savedTheme === "dark";


    if (isDark) {

        document.documentElement.classList.add(
            "dark"
        );

    } else {

        document.documentElement.classList.remove(
            "dark"
        );

    }


    return isDark;

};



function Navbar() {


    /* =====================================================
       THEME
       ===================================================== */

    const [
        darkMode,
        setDarkMode
    ] = useState(
        getInitialDarkMode
    );



    /* =====================================================
       PROFILE
       ===================================================== */

    const [
        showProfile,
        setShowProfile
    ] = useState(false);



    const [
        profile,
        setProfile
    ] = useState(() => {

        const savedProfile =
            localStorage.getItem(
                "redhus-profile"
            );


        if (savedProfile) {

            try {

                return JSON.parse(
                    savedProfile
                );

            } catch {

                // Ignore invalid localStorage data

            }

        }


        return {

            name: "RedhuS AI User",

            email: "user@redhus.ai",

            notifications: true

        };

    });



    /* =====================================================
       NOTIFICATIONS
       ===================================================== */

    const [
        notifications,
        setNotifications
    ] = useState([]);


    const [
        unreadCount,
        setUnreadCount
    ] = useState(0);


    const [
        showNotifications,
        setShowNotifications
    ] = useState(false);



    /* =====================================================
       REFS
       ===================================================== */

    const notificationRef =
        useRef(null);


    const profileRef =
        useRef(null);



    /* =====================================================
       APPLY THEME
       ===================================================== */

    useEffect(() => {

        const root =
            document.documentElement;


        if (darkMode) {

            root.classList.add(
                "dark"
            );


            localStorage.setItem(
                "redhus-theme",
                "dark"
            );

        } else {

            root.classList.remove(
                "dark"
            );


            localStorage.setItem(
                "redhus-theme",
                "light"
            );

        }

    }, [darkMode]);



    /* =====================================================
       FETCH NOTIFICATIONS
       ===================================================== */

    const loadNotifications =
        async () => {

            try {

                const [
                    notificationResponse,
                    countResponse
                ] = await Promise.all([

                    API.get(
                        "/notifications/unread"
                    ),

                    API.get(
                        "/notifications/count"
                    )

                ]);


                const notificationData =
                    notificationResponse
                        ?.data
                        ?.data;


                const countData =
                    countResponse
                        ?.data
                        ?.count;


                if (
                    Array.isArray(
                        notificationData
                    )
                ) {

                    setNotifications(
                        notificationData
                    );

                }


                if (
                    typeof countData === "number"
                ) {

                    setUnreadCount(
                        countData
                    );

                }

            } catch (error) {

                console.error(
                    "Failed to load notifications:",
                    error
                );

            }

        };



    /* =====================================================
       LOAD NOTIFICATIONS ON START
       ===================================================== */

    useEffect(() => {

        loadNotifications();


        const interval =
            setInterval(
                loadNotifications,
                15000
            );


        return () => {

            clearInterval(
                interval
            );

        };

    }, []);



    /* =====================================================
       CLOSE DROPDOWNS WHEN CLICKING OUTSIDE
       ===================================================== */

    useEffect(() => {

        const handleOutsideClick =
            (event) => {


                if (
                    notificationRef.current &&
                    !notificationRef.current.contains(
                        event.target
                    )
                ) {

                    setShowNotifications(
                        false
                    );

                }


                if (
                    profileRef.current &&
                    !profileRef.current.contains(
                        event.target
                    )
                ) {

                    setShowProfile(
                        false
                    );

                }

            };


        document.addEventListener(
            "mousedown",
            handleOutsideClick
        );


        return () => {

            document.removeEventListener(
                "mousedown",
                handleOutsideClick
            );

        };

    }, []);



    /* =====================================================
       SAVE PROFILE
       ===================================================== */

    const saveProfile = () => {

        localStorage.setItem(

            "redhus-profile",

            JSON.stringify(
                profile
            )

        );


        setShowProfile(
            false
        );

    };



    /* =====================================================
       MARK ALL NOTIFICATIONS READ
       ===================================================== */

    const markAllAsRead =
        async () => {

            try {

                await API.put(
                    "/notifications/read-all"
                );


                setUnreadCount(
                    0
                );


                setNotifications(
                    []
                );

            } catch (error) {

                console.error(
                    "Failed to mark notifications:",
                    error
                );

            }

        };



    /* =====================================================
       OPEN NOTIFICATIONS
       ===================================================== */

    const handleNotificationClick =
        () => {

            setShowNotifications(
                !showNotifications
            );


            if (!showNotifications) {

                loadNotifications();

            }

        };



    /* =====================================================
       FORMAT NOTIFICATION TIME
       ===================================================== */

    const formatNotificationTime =
        (date) => {

            if (!date) {

                return "";

            }


            const notificationDate =
                new Date(date);


            const now =
                new Date();


            const difference =
                Math.floor(
                    (
                        now -
                        notificationDate
                    ) / 1000
                );


            if (
                difference < 60
            ) {

                return "Just now";

            }


            if (
                difference < 3600
            ) {

                return `${Math.floor(
                    difference / 60
                )}m ago`;

            }


            if (
                difference < 86400
            ) {

                return `${Math.floor(
                    difference / 3600
                )}h ago`;

            }


            return notificationDate
                .toLocaleDateString();

        };



    /* =====================================================
       RENDER
       ===================================================== */

    return (

        <header
            className="
                fixed

                top-0
                right-0
                left-0

                md:left-64

                z-50

                h-24

                border-b
                border-slate-200
                dark:border-slate-800

                bg-white/95
                dark:bg-slate-900/95

                backdrop-blur-xl

                px-4
                md:px-6

                transition-colors
                duration-300
            "
        >

            <div
                className="
                    h-full

                    flex
                    items-center
                    justify-between
                "
            >


                {/* =================================================
                    BRAND
                   ================================================= */}

                <div>

                    <h1
                        className="
                            text-xl
                            md:text-2xl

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
                        "
                    >

                        AI Service Desk Intelligence

                    </p>

                </div>



                {/* =================================================
                    ACTIONS
                   ================================================= */}

                <div
                    className="
                        flex
                        items-center

                        gap-2
                        md:gap-5
                    "
                >


                    {/* =================================================
                        NOTIFICATIONS
                       ================================================= */}

                    <div
                        ref={notificationRef}
                        className="relative"
                    >

                        <button
                            type="button"

                            onClick={
                                handleNotificationClick
                            }

                            className="
                                relative

                                p-2

                                rounded-xl

                                text-slate-600
                                dark:text-slate-300

                                hover:bg-slate-100
                                dark:hover:bg-slate-800

                                hover:text-red-600
                                dark:hover:text-red-400

                                transition
                            "

                            aria-label="Notifications"
                        >

                            <Bell
                                size={21}
                            />


                            {unreadCount > 0 && (

                                <span
                                    className="
                                        absolute

                                        -top-1
                                        -right-1

                                        min-w-4
                                        h-4

                                        px-1

                                        flex
                                        items-center
                                        justify-center

                                        rounded-full

                                        bg-red-600
                                        text-white

                                        text-[10px]
                                        font-bold
                                    "
                                >

                                    {unreadCount > 99
                                        ? "99+"
                                        : unreadCount}

                                </span>

                            )}

                        </button>



                        {/* =================================================
                            NOTIFICATION DROPDOWN
                           ================================================= */}

                        {showNotifications && (

                            <div
                                className="
                                    absolute

                                    right-0
                                    top-12

                                    w-[350px]
                                    max-w-[calc(100vw-2rem)]

                                    overflow-hidden

                                    rounded-2xl

                                    border
                                    border-slate-200
                                    dark:border-slate-700

                                    bg-white
                                    dark:bg-slate-900

                                    shadow-2xl
                                "
                            >

                                <div
                                    className="
                                        flex
                                        items-center
                                        justify-between

                                        px-4
                                        py-4

                                        border-b
                                        border-slate-200
                                        dark:border-slate-800
                                    "
                                >

                                    <div>

                                        <h3
                                            className="
                                                font-bold

                                                text-slate-900
                                                dark:text-white
                                            "
                                        >

                                            Notifications

                                        </h3>


                                        <p
                                            className="
                                                text-xs

                                                text-slate-500
                                                dark:text-slate-400
                                            "
                                        >

                                            {unreadCount} unread

                                        </p>

                                    </div>



                                    {unreadCount > 0 && (

                                        <button
                                            type="button"

                                            onClick={
                                                markAllAsRead
                                            }

                                            className="
                                                flex
                                                items-center
                                                gap-1

                                                text-xs
                                                font-medium

                                                text-red-600
                                                dark:text-red-400

                                                hover:text-red-700
                                            "
                                        >

                                            <CheckCheck
                                                size={14}
                                            />

                                            Mark all read

                                        </button>

                                    )}

                                </div>



                                <div
                                    className="
                                        max-h-[400px]

                                        overflow-y-auto
                                    "
                                >

                                    {notifications.length === 0 ? (

                                        <div
                                            className="
                                                px-6
                                                py-10

                                                text-center
                                            "
                                        >

                                            <div
                                                className="
                                                    mx-auto
                                                    mb-3

                                                    w-10
                                                    h-10

                                                    rounded-full

                                                    bg-slate-100
                                                    dark:bg-slate-800

                                                    flex
                                                    items-center
                                                    justify-center
                                                "
                                            >

                                                <Check
                                                    size={20}

                                                    className="
                                                        text-green-500
                                                    "
                                                />

                                            </div>


                                            <p
                                                className="
                                                    text-sm
                                                    font-medium

                                                    text-slate-700
                                                    dark:text-slate-200
                                                "
                                            >

                                                You're all caught up

                                            </p>


                                            <p
                                                className="
                                                    mt-1

                                                    text-xs

                                                    text-slate-500
                                                    dark:text-slate-400
                                                "
                                            >

                                                No new notifications

                                            </p>

                                        </div>

                                    ) : (

                                        notifications.map(
                                            (
                                                notification
                                            ) => (

                                                <div
                                                    key={
                                                        notification.notification_id
                                                    }

                                                    className="
                                                        px-4
                                                        py-3

                                                        border-b
                                                        border-slate-100
                                                        dark:border-slate-800

                                                        hover:bg-slate-50
                                                        dark:hover:bg-slate-800/60

                                                        transition
                                                    "
                                                >

                                                    <div
                                                        className="
                                                            flex
                                                            gap-3
                                                        "
                                                    >

                                                        <div
                                                            className="
                                                                flex-shrink-0

                                                                w-9
                                                                h-9

                                                                rounded-xl

                                                                bg-red-50
                                                                dark:bg-red-950/40

                                                                flex
                                                                items-center
                                                                justify-center
                                                            "
                                                        >

                                                            <Bell
                                                                size={16}

                                                                className="
                                                                    text-red-600
                                                                    dark:text-red-400
                                                                "
                                                            />

                                                        </div>


                                                        <div
                                                            className="
                                                                min-w-0
                                                                flex-1
                                                            "
                                                        >

                                                            <p
                                                                className="
                                                                    text-sm
                                                                    font-semibold

                                                                    text-slate-900
                                                                    dark:text-white
                                                                "
                                                            >

                                                                {
                                                                    notification.title
                                                                }

                                                            </p>


                                                            <p
                                                                className="
                                                                    mt-1

                                                                    text-xs
                                                                    leading-5

                                                                    text-slate-600
                                                                    dark:text-slate-400
                                                                "
                                                            >

                                                                {
                                                                    notification.message
                                                                }

                                                            </p>


                                                            <p
                                                                className="
                                                                    mt-1

                                                                    text-[10px]

                                                                    text-slate-400
                                                                    dark:text-slate-500
                                                                "
                                                            >

                                                                {
                                                                    formatNotificationTime(
                                                                        notification.created_at
                                                                    )
                                                                }

                                                            </p>

                                                        </div>

                                                    </div>

                                                </div>

                                            )
                                        )

                                    )}

                                </div>

                            </div>

                        )}

                    </div>



                    {/* =================================================
                        THEME TOGGLE
                       ================================================= */}

                    <div
                        className="
                            flex
                            items-center
                            gap-2
                        "
                    >

                        {darkMode ? (

                            <Moon
                                size={17}

                                className="
                                    text-slate-300
                                "
                            />

                        ) : (

                            <Sun
                                size={17}

                                className="
                                    text-amber-500
                                "
                            />

                        )}


                        <Toggle
                            enabled={darkMode}

                            setEnabled={
                                setDarkMode
                            }
                        />

                    </div>



                    {/* =================================================
                        PROFILE
                       ================================================= */}

                    <div
                        ref={profileRef}

                        className="relative"
                    >

                        <button
                            type="button"

                            onClick={() =>
                                setShowProfile(
                                    !showProfile
                                )
                            }

                            className="
                                p-1

                                rounded-full

                                text-slate-600
                                dark:text-slate-300

                                hover:text-red-600
                                dark:hover:text-red-400

                                transition
                            "

                            aria-label="Open profile"
                        >

                            <UserCircle
                                size={32}
                            />

                        </button>



                        {/* =================================================
                            PROFILE DROPDOWN
                           ================================================= */}

                        {showProfile && (

                            <div
                                className="
                                    absolute

                                    right-0
                                    top-12

                                    w-[360px]
                                    max-w-[calc(100vw-2rem)]

                                    rounded-2xl

                                    border
                                    border-slate-200
                                    dark:border-slate-700

                                    bg-white
                                    dark:bg-slate-900

                                    shadow-2xl

                                    overflow-hidden
                                "
                            >


                                {/* Profile Header */}

                                <div
                                    className="
                                        px-5
                                        py-5

                                        bg-slate-50
                                        dark:bg-slate-800/70

                                        border-b
                                        border-slate-200
                                        dark:border-slate-700
                                    "
                                >

                                    <div
                                        className="
                                            flex
                                            items-center
                                            gap-3
                                        "
                                    >

                                        <div
                                            className="
                                                w-12
                                                h-12

                                                rounded-full

                                                bg-red-100
                                                dark:bg-red-950/50

                                                flex
                                                items-center
                                                justify-center
                                            "
                                        >

                                            <User
                                                size={24}

                                                className="
                                                    text-red-600
                                                    dark:text-red-400
                                                "
                                            />

                                        </div>


                                        <div>

                                            <h3
                                                className="
                                                    font-bold

                                                    text-slate-900
                                                    dark:text-white
                                                "
                                            >

                                                Profile

                                            </h3>


                                            <p
                                                className="
                                                    text-xs

                                                    text-slate-500
                                                    dark:text-slate-400
                                                "
                                            >

                                                Manage your preferences

                                            </p>

                                        </div>

                                    </div>

                                </div>



                                {/* Profile Content */}

                                <div
                                    className="
                                        p-5
                                        space-y-4
                                    "
                                >


                                    {/* Name */}

                                    <div>

                                        <label
                                            className="
                                                block

                                                mb-1.5

                                                text-xs
                                                font-semibold

                                                text-slate-600
                                                dark:text-slate-300
                                            "
                                        >

                                            Name

                                        </label>


                                        <div
                                            className="
                                                flex
                                                items-center
                                                gap-2

                                                px-3
                                                py-2.5

                                                rounded-xl

                                                border
                                                border-slate-200
                                                dark:border-slate-700

                                                bg-white
                                                dark:bg-slate-800
                                            "
                                        >

                                            <User
                                                size={16}

                                                className="
                                                    text-slate-400
                                                "
                                            />


                                            <input
                                                value={
                                                    profile.name
                                                }

                                                onChange={(event) =>
                                                    setProfile({
                                                        ...profile,
                                                        name:
                                                            event.target.value
                                                    })
                                                }

                                                className="
                                                    w-full

                                                    bg-transparent

                                                    outline-none

                                                    text-sm

                                                    text-slate-900
                                                    dark:text-white

                                                    placeholder:text-slate-400
                                                "

                                                placeholder="Enter your name"
                                            />

                                        </div>

                                    </div>



                                    {/* Email */}

                                    <div>

                                        <label
                                            className="
                                                block

                                                mb-1.5

                                                text-xs
                                                font-semibold

                                                text-slate-600
                                                dark:text-slate-300
                                            "
                                        >

                                            Email

                                        </label>


                                        <div
                                            className="
                                                flex
                                                items-center
                                                gap-2

                                                px-3
                                                py-2.5

                                                rounded-xl

                                                border
                                                border-slate-200
                                                dark:border-slate-700

                                                bg-white
                                                dark:bg-slate-800
                                            "
                                        >

                                            <Mail
                                                size={16}

                                                className="
                                                    text-slate-400
                                                "
                                            />


                                            <input
                                                value={
                                                    profile.email
                                                }

                                                onChange={(event) =>
                                                    setProfile({
                                                        ...profile,
                                                        email:
                                                            event.target.value
                                                    })
                                                }

                                                className="
                                                    w-full

                                                    bg-transparent

                                                    outline-none

                                                    text-sm

                                                    text-slate-900
                                                    dark:text-white

                                                    placeholder:text-slate-400
                                                "

                                                placeholder="Enter your email"
                                            />

                                        </div>

                                    </div>



                                    {/* Role */}

                                    <div>

                                        <label
                                            className="
                                                block

                                                mb-1.5

                                                text-xs
                                                font-semibold

                                                text-slate-600
                                                dark:text-slate-300
                                            "
                                        >

                                            Role

                                        </label>


                                        <div
                                            className="
                                                flex
                                                items-center
                                                gap-2

                                                px-3
                                                py-2.5

                                                rounded-xl

                                                bg-slate-100
                                                dark:bg-slate-800
                                            "
                                        >

                                            <Shield
                                                size={16}

                                                className="
                                                    text-red-500
                                                "
                                            />


                                            <span
                                                className="
                                                    text-sm

                                                    text-slate-700
                                                    dark:text-slate-200
                                                "
                                            >

                                                AI Service Desk User

                                            </span>

                                        </div>

                                    </div>



                                    {/* Notifications Preference */}

                                    <div
                                        className="
                                            flex
                                            items-center
                                            justify-between

                                            py-2
                                        "
                                    >

                                        <div
                                            className="
                                                flex
                                                items-center
                                                gap-3
                                            "
                                        >

                                            <div
                                                className="
                                                    w-9
                                                    h-9

                                                    rounded-xl

                                                    bg-slate-100
                                                    dark:bg-slate-800

                                                    flex
                                                    items-center
                                                    justify-center
                                                "
                                            >

                                                <Bell
                                                    size={17}

                                                    className="
                                                        text-slate-600
                                                        dark:text-slate-300
                                                    "
                                                />

                                            </div>


                                            <div>

                                                <p
                                                    className="
                                                        text-sm
                                                        font-medium

                                                        text-slate-800
                                                        dark:text-white
                                                    "
                                                >

                                                    Notifications

                                                </p>


                                                <p
                                                    className="
                                                        text-[11px]

                                                        text-slate-500
                                                        dark:text-slate-400
                                                    "
                                                >

                                                    Receive system alerts

                                                </p>

                                            </div>

                                        </div>


                                        <Toggle
                                            enabled={
                                                profile.notifications
                                            }

                                            setEnabled={
                                                (value) =>
                                                    setProfile({
                                                        ...profile,
                                                        notifications:
                                                            value
                                                    })
                                            }
                                        />

                                    </div>



                                    {/* Theme Preference */}

                                    <div
                                        className="
                                            flex
                                            items-center
                                            justify-between

                                            py-2
                                        "
                                    >

                                        <div
                                            className="
                                                flex
                                                items-center
                                                gap-3
                                            "
                                        >

                                            <div
                                                className="
                                                    w-9
                                                    h-9

                                                    rounded-xl

                                                    bg-slate-100
                                                    dark:bg-slate-800

                                                    flex
                                                    items-center
                                                    justify-center
                                                "
                                            >

                                                {darkMode ? (

                                                    <Moon
                                                        size={17}

                                                        className="
                                                            text-slate-300
                                                        "
                                                    />

                                                ) : (

                                                    <Sun
                                                        size={17}

                                                        className="
                                                            text-amber-500
                                                        "
                                                    />

                                                )}

                                            </div>


                                            <div>

                                                <p
                                                    className="
                                                        text-sm
                                                        font-medium

                                                        text-slate-800
                                                        dark:text-white
                                                    "
                                                >

                                                    Theme

                                                </p>


                                                <p
                                                    className="
                                                        text-[11px]

                                                        text-slate-500
                                                        dark:text-slate-400
                                                    "
                                                >

                                                    {darkMode
                                                        ? "Dark mode"
                                                        : "Light mode"}

                                                </p>

                                            </div>

                                        </div>


                                        <Toggle
                                            enabled={
                                                darkMode
                                            }

                                            setEnabled={
                                                setDarkMode
                                            }
                                        />

                                    </div>



                                    {/* Buttons */}

                                    <div
                                        className="
                                            pt-3

                                            flex
                                            gap-2
                                        "
                                    >

                                        <button
                                            type="button"

                                            onClick={() =>
                                                setShowProfile(
                                                    false
                                                )
                                            }

                                            className="
                                                flex-1

                                                px-4
                                                py-2.5

                                                rounded-xl

                                                border
                                                border-slate-200
                                                dark:border-slate-700

                                                text-sm
                                                font-medium

                                                text-slate-700
                                                dark:text-slate-200

                                                hover:bg-slate-50
                                                dark:hover:bg-slate-800

                                                transition
                                            "
                                        >

                                            Cancel

                                        </button>


                                        <button
                                            type="button"

                                            onClick={
                                                saveProfile
                                            }

                                            className="
                                                flex-1

                                                px-4
                                                py-2.5

                                                rounded-xl

                                                bg-red-600
                                                hover:bg-red-700

                                                text-white

                                                text-sm
                                                font-semibold

                                                transition

                                                shadow-sm
                                                shadow-red-500/20
                                            "
                                        >

                                            Save Changes

                                        </button>

                                    </div>

                                </div>

                            </div>

                        )}

                    </div>

                </div>

            </div>

        </header>

    );

}


export default Navbar;