import {
Users
} from "lucide-react";


function TeamCard({team}){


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
gap-3
items-center
">


<Users
className="text-blue-600"
/>


<h2 className="
font-bold
text-xl
">

Recommended Team

</h2>


</div>



<div className="
mt-5
bg-blue-50
rounded-2xl
p-5
">


<p className="
font-bold
text-lg
">

{team}

</p>


</div>



</div>

);


}


export default TeamCard;