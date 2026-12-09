import re
import shutil
import subprocess
from pathlib import Path

import pytest


VISUALIZATIONS = Path(__file__).resolve().parents[1] / "code" / "visualizations"


def check_model(page, model_id, assertions):
    node = shutil.which("node")
    if not node:
        pytest.skip("Node.js is required to check the inline JavaScript models")
    html = (VISUALIZATIONS / page).read_text(encoding="utf-8")
    script = re.search(rf'<script id="{model_id}">(.*?)</script>', html, flags=re.DOTALL)
    assert script, model_id
    program = 'const assert = require("node:assert/strict");\n' + script[1] + assertions
    result = subprocess.run([node, "-e", program], capture_output=True, text=True, timeout=15)
    assert result.returncode == 0, result.stderr


def test_fixed_relu_network_solves_xor_and_single_boundary_does_not():
    check_model("perceptron-xor.html", "perceptron-model", """
const predict = (architecture, settings) => INPUTS.map(([x, y]) =>
  classify(neuron(x, y, architecture, settings).score));
assert.deepEqual(predict("single", {first: 1, second: 1, bias: -0.5}), TARGETS.OR);
assert.deepEqual(predict("single", {first: 1, second: 1, bias: -1.5}), TARGETS.AND);
for (let first = -3; first <= 3; first += 0.25) {
  for (let second = -3; second <= 3; second += 0.25) {
    for (let bias = -4; bias <= 4; bias += 0.25) {
      assert.notDeepEqual(predict("single", {first, second, bias}), TARGETS.XOR);
    }
  }
}
assert.deepEqual(predict("identity"), [0, 0, 0, 0]);
assert.deepEqual(predict("relu"), TARGETS.XOR);
""")


def test_causal_attention_ignores_future_target_but_responds_to_prefix():
    check_model("causal-attention.html", "attention-model", """
const prefix = promptTokens("示波器");
const current = prefix.length - 1;
const first = [...prefix, "示波器", "。"];
const second = [...prefix, "仪器", "。"];
for (const head of [0, 1]) {
  const terms = attentionRow(first, current, head, true).terms;
  assert.ok(Math.abs(terms.reduce((sum, term) => sum + term.weight, 0) - 1) < 1e-12);
  assert.deepEqual(terms.slice(current + 1).map(term => term.weight), [0, 0]);
  assert.deepEqual(attentionRow(first, current, head, true).weighted,
    attentionRow(second, current, head, true).weighted);
}
assert.deepEqual(nextDistribution(first, current, true), nextDistribution(second, current, true));
assert.notDeepEqual(nextDistribution(first, current, false), nextDistribution(second, current, false));
const argmax = values => values.indexOf(Math.max(...values));
const start = VOCABULARY[argmax(nextDistribution(prefix, current, true))];
assert.equal(start, "示波器");
const changed = promptTokens("显微镜");
assert.equal(VOCABULARY[argmax(nextDistribution(changed, current, true))], "显微镜");
assert.equal(VOCABULARY[argmax(nextDistribution([...prefix, start], current + 1, true))], "。");
""")


def test_music_bptt_gradient_and_held_out_comparison():
    check_model("rnn-music-transfer.html", "music-model", """
const tunes = Object.values(DATA).flat();
assert.equal(new Set(tunes).size, tunes.length);
assert.ok(tunes.every(tune => encode(tune).every(note => note >= 0)));
const compareTune = "C D E G";
const initial = initialNetwork();
const trainedOne = train(initial, [compareTune], 1);
const epsilon = 1e-5;
for (const [name, weights] of Object.entries(initial)) {
  const index = name === "input" ? NOTE_COUNT + encode(compareTune)[1] : Math.floor(weights.length / 3);
  const original = weights[index];
  weights[index] = original + epsilon;
  const plus = evaluate(initial, [compareTune]).loss;
  weights[index] = original - epsilon;
  const minus = evaluate(initial, [compareTune]).loss;
  weights[index] = original;
  const numerical = (plus - minus) / (2 * epsilon);
  const analytic = (original - trainedOne[name][index]) / 0.19;
  assert.ok(Math.abs(numerical - analytic) < 1e-7, name);
}
const pretrained = train(initial, DATA.sourceTrain, SOURCE_ROUNDS);
assert.deepEqual(initial, initialNetwork());
assert.ok(evaluate(pretrained, DATA.sourceTest).loss < evaluate(initial, DATA.sourceTest).loss);
const scratch = train(initial, DATA.targetTrain, TARGET_ROUNDS);
const adapted = train(pretrained, DATA.targetTrain, TARGET_ROUNDS);
const scratchTest = evaluate(scratch, DATA.targetTest);
const adaptedTest = evaluate(adapted, DATA.targetTest);
assert.ok(adaptedTest.loss < evaluate(pretrained, DATA.targetTest).loss);
assert.ok(adaptedTest.accuracy > scratchTest.accuracy);
assert.ok(adaptedTest.loss > scratchTest.loss);
const first = nextNoteDistribution(adapted, encode("C D E"));
const second = nextNoteDistribution(adapted, [...encode("C D E"), bestNote(first)]);
assert.ok(Math.abs(first.reduce((sum, value) => sum + value, 0) - 1) < 1e-12);
assert.notDeepEqual(first, second);
assert.equal(sampleNote(first, 0), 0);
assert.equal(sampleNote(first, 1 - 1e-12), NOTES.length - 1);
""")
