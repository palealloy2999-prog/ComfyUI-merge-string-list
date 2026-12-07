import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("merge_string_list_test", ROOT / "__init__.py", submodule_search_locations=[str(ROOT)])
package = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = package
spec.loader.exec_module(package)


class MergeStringListTests(unittest.TestCase):
    def test_registration_and_list_execution(self):
        self.assertEqual(set(package.NODE_CLASS_MAPPINGS), {"MergeStringList"})
        self.assertEqual(package.NODE_DISPLAY_NAME_MAPPINGS, {"MergeStringList": "Merge String List"})
        node = package.NODE_CLASS_MAPPINGS["MergeStringList"]
        self.assertEqual(node.__name__, "MergeStringList")
        self.assertTrue(node.INPUT_IS_LIST)
        result = node().merge(["blue_eyes, long_hair", "BLUE_EYES, smile"], separator=[", "], sort_tags=[False], case_sensitive=[False])
        self.assertEqual(result["result"], ("blue_eyes, long_hair, smile",))
        self.assertEqual(result["ui"]["text"], ["blue_eyes, long_hair, smile"])


if __name__ == "__main__":
    unittest.main()
