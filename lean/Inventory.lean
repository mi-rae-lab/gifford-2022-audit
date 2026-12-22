import Recheck

open Lean Meta in
run_meta do
  let env ← getEnv
  for (name, ci) in env.constants.toList do
    unless name.getPrefix == `Audit do continue
    unless ci.isTheorem do continue
    let axioms ← collectAxioms name
    let uses := ci.getUsedConstantsAsSet.toArray.map toString
    let typ ← ppExpr ci.type
    let binders ← forallTelescope ci.type fun xs _ => xs.mapM fun x => do
      let decl ← x.fvarId!.getDecl
      let repr ← ppExpr decl.type
      pure (Json.mkObj [("name", toJson decl.userName.toString), ("type", toJson repr.pretty)])
    let row := Json.mkObj [("name", toJson name.toString), ("type", toJson typ.pretty),
      ("axioms", toJson (axioms.map toString)), ("uses", toJson uses), ("binders", toJson binders)]
    IO.println row.compress
