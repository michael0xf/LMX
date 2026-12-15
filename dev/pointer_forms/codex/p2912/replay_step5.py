"""Recreate a private 29.12 candidate tree from the accepted a4e inputs and reviewed patches."""
import argparse
import hashlib
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PRODUCERS = ROOT / "dev/leaf_writer/opus/l1"
BASE_COMMIT = "6ca4e69403e84beb413daba9fe7d32b5278561fc"
SONNET = "dev/pointer_forms/sonnet/s5"
HELPER = "dev/pointer_forms/helper/s5"
FILES = {
    "tools/build.lm2": SONNET,
    "src/l2src/lmx_types.lm2": SONNET,
    "src/l2src/lmx_graph.lm2": SONNET,
    "src/l2src/l2_graph_tool.lm2": SONNET,
    "src/l2src/l2_graph_build.lm2": SONNET,
    "src/l2src/lmx_graph_run.lm2": HELPER,
}
LOCAL_LINK = (
    "step5-structure-address", "step4-retained-pointer", "step4-model-formal",
    "step4-code-word", "step4-for-header", "step5-link-result",
    "step5-returned-link-address", "step4-bare-flow", "step5-local-link",
)
LINK_ARRAY = (*LOCAL_LINK, "step5-link-array")
LINK_FORMAL = (*LINK_ARRAY, "step5-link-formal")
RAW_ARRAY = (*LINK_FORMAL, "step5-link-raw-array")
STREAM = (*RAW_ARRAY, "step5-link-stream")
JOINT = (*STREAM, "step5-link-scope", "step4-dereferenced-place", "step5-operator-pointer-contract")
OPERATOR_SHAPE = (*JOINT, "step5-operator-template", "step5-observer-data-address")
DECLARATION_FORM = (*OPERATOR_SHAPE, "step5-named-declaration-form")
COORDINATES = (*DECLARATION_FORM, "step5-array-coordinates")
COORDINATE_PATHS = (*COORDINATES, "step5-structure-index-test-path")
COMPOUND = (*COORDINATE_PATHS, "step5-structure-index-corpus", "step5-compound-token", "step5-compound-write")
PRIORITY_QUERY = (*COMPOUND, "step5-priority-query")
ARRAY_RESULT = (*PRIORITY_QUERY, "step5-completed-frame-boundary", "step5-array-result-type")
GROUP_DATA = (*ARRAY_RESULT, "step5-structure-slot-deref", "step5-compact-group-address", "step5-array-result-transport")
SELECTED_OPERATORS = (*GROUP_DATA, "step5-selected-operators")
ONE_SIDED_OPERATORS = (*SELECTED_OPERATORS, "step5-unary-operator-assignment")
LINK_OPERANDS = (*ONE_SIDED_OPERATORS, "step5-resume-link-operands")
ORDINARY_ACTUALS = (*LINK_OPERANDS, "step5-group-ordinary-actuals")
# Ordered inputs and SHA-256 of the entire resulting manifest, including the test corpus.
CHECKPOINTS = {
    "local-link": (LOCAL_LINK, "12cb24d54fbde26629d04661a19ead6fc80cb82b746489a0786f7d44f2dd3d74"),
    "link-array": (LINK_ARRAY, "21ab3ac37454e70da9700c984978cc68c7ce0876f6fa83dfd79d1cb40b46b2e3"),
    "link-formal": (LINK_FORMAL, "b0fd093391041fd025c9fabb04b4987cc7961ddf931e853c3130bddcb4ccd5fb"),
    "raw-array": (RAW_ARRAY, "ca4ac4e836bc3fdf08a12330c48cc731e99613f7a6adff86e3c503117c1ee243"),
    "deref-place": ((*RAW_ARRAY, "step4-dereferenced-place"), "0e6f9f764a5dbfea75fb667d0187ee98b19b23cf2480fc2d332450a0f6cc898e"),
    "joint": (JOINT, "735f8eebfdff281f6b7cf83edc8717dc44ffb95509e62848a682b26f0192fcab"),
    "operator-shape": (OPERATOR_SHAPE, "c2da093a3df8c289b514a5642116c78c7be376c2f1a2917635e8dc47250cda08"),
    "declaration-form": (DECLARATION_FORM,
                         "330e26def96fe4d84a839b32953cdb2ffc0e4af48314ef299fcca94c4de3db0c"),
    "compound-write": (COMPOUND, "29fc98fafe0faf7148a0e480b06e3808598b6e33e08ae6040029e213ddc0d529"),
    "priority-query": (PRIORITY_QUERY,
                       "85b7e049d8ea7fdac23ae40646b4e512e27b9fa0646a479965adcf32c8c108aa"),
    "array-result": (ARRAY_RESULT,
                     "6f495158fe0a1960230c46edc5266f3d73ef2b1dffbaa6e8ef964cd3a5a2a608"),
    "group-data": (GROUP_DATA,
                   "02592eeba7da9049853b406e6546e4fe32cef3e03632d81ff000141c9f39d9b7"),
    "selected-operators": (SELECTED_OPERATORS,
                           "ce38f3ae0d98df50d44d30e4d31f776d2d061babfcdbb6e76267b4bad09af0e9"),
    "one-sided-operators": (ONE_SIDED_OPERATORS,
                            "6d9dca9787ea763e5ccfc8427a73cdc01000d6edc6b892fb105295bba4a00329"),
    "link-operands": (LINK_OPERANDS,
                      "44e061e02ea7df01b6c85bddfea0531d1f5ba432af6e27ebd2f7c98f6f81721d"),
    "ordinary-actuals": (ORDINARY_ACTUALS,
                        "cffef8922989e25bee92f15d5db22985bf016003d3ea4f704a593a1ca9165573"),
    "argument-order": ((*ORDINARY_ACTUALS, "step5-index-and-argument-order"),
                       "705de609b946a9dc3bb0fbdcba7a2df99ea5425d6bc8ba81be064fc9c0da3ed0"),
    "coordinate-fixtures": ((*COORDINATE_PATHS, "step5-structure-index-corpus"),
                            "8d40fddb8710df8ba601cec0725fad84d93eaf404c63f312bd78c38b1cf7c54f"),
    "coordinate-paths": (COORDINATE_PATHS,
                         "a53c648aaaebf858f04c7633a46e59fe12fbf818ea414c9f420ca99d4deaf7d9"),
    "coordinates": (COORDINATES,
                    "690cca02b27886aef40bb1ed77020ddee43a9af24b3c74ea3d4cf2a7f5a63411"),
    "compound-tokens": ((*DECLARATION_FORM, "step5-compound-token"),
                        "9a1645e0a678e8c9bf11632e1c4dbcf98c6c10fdccece291dc56c8ef36d24144"),
    "stream": (STREAM, "59300dda7d6b42239c9a3de22bedba7eebe7affb13eaf60a4eec36ec531720a1"),
}


def replay(checkpoint, out):
    base = PRODUCERS / "tree-a4e"
    accepted = ROOT / "build2/opus-lw/stage-a4e/inputs.sha256"
    if (base / "inputs.sha256").read_bytes() != accepted.read_bytes():
        raise ValueError("the a4e tree and accepted stage manifests differ")
    patches, expected = CHECKPOINTS[checkpoint]
    files = FILES.copy()
    if "step5-operator-pointer-contract" in patches:
        files["src/l2src/lmx_implements.lm2"] = "selfbuild"
    if "step5-structure-index-test-path" in patches:
        files["tests/dyn/graph_call_frames.lm2"] = SONNET
        files["tests/dyn/graph_private_binding.lm2"] = "dev/leaf_writer/haiku/l1_3"
    if "step5-structure-index-corpus" in patches:
        for name in ("index_cycle_paths.lm3", "index_cycle_paths.expected", "receiving_names.lm2", "receiving_names.expected"):
            files[f"tests/graph/{name}"] = "selfbuild"
    if "step5-compound-token" in patches:
        files["src/l2src/p0_scan.lm2"] = "selfbuild"
    if "step5-observer-data-address" in patches:
        files["tests/dyn/graph_fn_data_typed.lm2"] = SONNET
    out.mkdir(parents=True, exist_ok=False)
    for name, owner in files.items():
        rel = f"{owner}/{name}"
        path = out / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(subprocess.check_output(["git", "show", f"{BASE_COMMIT}:{rel}"], cwd=ROOT))
    for name in patches:
        subprocess.run(["git", "apply", "--no-index", "--whitespace=error", HERE / (name + ".patch")],
                       cwd=out, check=True)
    kernel = out / "kernel"
    for name, owner in files.items():
        dest = kernel / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((out / owner / name).read_bytes())
    tree = out / "tree"
    subprocess.run([sys.executable, "-I", "-B", PRODUCERS / "overlay_tree.py", ROOT, base, tree, kernel],
                   check=True)
    digest = hashlib.sha256((tree / "inputs.sha256").read_bytes()).hexdigest()
    if digest != expected:
        raise ValueError(f"{checkpoint}: expected {expected}, obtained {digest}")
    print(f"{tree}\ninputs.sha256 {digest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkpoint", choices=CHECKPOINTS)
    parser.add_argument("new_directory", type=Path)
    args = parser.parse_args()
    replay(args.checkpoint, args.new_directory.resolve())
