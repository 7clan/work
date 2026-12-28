import test from "node:test";
import assert from "node:assert/strict";
import {parseDemo} from "../lib/demo.ts";
test("empty query has no simulation", () => assert.equal(parseDemo({}).selectedOutcome,undefined));
test("valid combinations", () => {
 for(const packageId of ["8","18","32"]) for(const provider of ["tabby","tamara","gateway"]) for(const result of ["success","declined","cancelled"]){
  const v=parseDemo({package:packageId,provider,result}); assert.equal(v.invalid,false); assert.equal(v.selectedPackage.id,packageId);assert.equal(v.selectedProvider.id,provider);assert.equal(v.selectedOutcome.id,result);
 }
});
test("invalid or repeated values cannot show a successful simulation", () => {
 for(const q of [{package:"<script>",provider:"tabby",result:"success"},{package:"8",provider:"bogus",result:"success"},{package:"8",result:"success"},{package:["8","32"],provider:"tabby",result:"success"},{result:"success"},{package:"8",provider:"tabby",result:"fake"}]){
   const v=parseDemo(q);assert.equal(v.invalid,true);assert.equal(v.selectedOutcome,undefined);
 }
});
