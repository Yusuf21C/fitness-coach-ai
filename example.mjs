import {coach} from "./index.mjs";
import assert from "node:assert/strict";
const check = assert.ok;
const profile = {goal:"strength",equipment:"dumbbells",days:3};
const example = coach(profile,[{effort:9,completed:true,discomfort:false}]);
check(example.sessions.length === 2 && example.sessions[0].sets === 2);
check(coach(profile,[]).sessions.length === 3);
check(coach(profile,[{effort:2,completed:false,discomfort:true}]).sessions.length === 0);
console.log(JSON.stringify(example,null,2));
