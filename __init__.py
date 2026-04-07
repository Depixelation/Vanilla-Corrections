import renpy
import renpy.ast as ast
from modloader.modclass import Mod, loadable_mod

@loadable_mod
class VanillaCorrections(Mod):
    def mod_info(self):
        return ("Vanilla Corrections", "v1.0", "Depixelation & Gemini-CLI")

    def mod_load(self):
        # Iterate over all statements in the game script
        for node in renpy.game.script.all_stmts:
            # Check if the node is a Say statement and belongs to the remy2 file
            if isinstance(node, ast.Say) and "remy2.rpy" in node.filename:
                # Target the specific lines in Remy's second date
                if "endo- or exothermic?" in node.what:
                    node.what = node.what.replace("exothermic", "ectothermic")
                elif "all reptiles are exothermic." in node.what:
                    node.what = node.what.replace("exothermic", "ectothermic")

    def mod_complete(self):
        pass
