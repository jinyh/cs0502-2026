from test_slide17_interactions import check_model


def test_filtering_matches_the_lecture_and_distinguishes_edge_directions():
    check_model("image-filtering.html", "filter-model", """
const lecture = exampleImage("lecture");
assert.deepEqual(filterWindow(lecture, 2, 2, KERNELS.box).patch,
  [[10, 20, 40], [10, 30, 50], [20, 30, 60]]);
for (const [name, expected] of Object.entries({box: 30, gx: -150, gy: -50})) {
  const response = filterImage(lecture, KERNELS[name]);
  assert.deepEqual(response.map(row => row.length), [5, 5, 5, 5, 5]);
  assert.equal(response[2][2], expected);
}
const vertical = exampleImage("vertical"), horizontal = exampleImage("horizontal");
assert.equal(filterWindow(vertical, 2, 2, KERNELS.gx).value, -600);
assert.equal(filterWindow(vertical, 2, 2, KERNELS.gy).value, 0);
assert.equal(filterWindow(horizontal, 2, 2, KERNELS.gx).value, 0);
assert.equal(filterWindow(horizontal, 2, 2, KERNELS.gy).value, -600);
assert.equal(filterWindow(vertical, 2, 0, KERNELS.gx).value, 0);
assert.equal(filterWindow(vertical, 1, 0, KERNELS.gy).value, 0);
assert.equal(filterWindow(exampleImage("noisy"), 1, 0, KERNELS.gy).value, -430);
""")


def test_cnn_counts_complete_windows_and_shares_weights_across_locations():
    check_model("cnn-convolution.html", "cnn-model", """
const a = layerShape(CONFIG_A), b = layerShape(CONFIG_B);
assert.deepEqual(a.starts, [0, 1, 2, 3, 4]);
assert.deepEqual(b.starts, [0, 2, 4, 6]);
assert.equal(a.output, 5);
assert.equal(b.output, 4);
assert.equal(a.parameters, 168);
assert.equal(b.parameters, 168);
assert.deepEqual(layerShape({...CONFIG_A, stride: 3}).starts, [0, 3]);
assert.equal(layerShape({...CONFIG_A, filters: 4}).parameters, 112);
assert.equal(layerShape({...CONFIG_A, size: 1}).parameters, 24);

const first = cnnWindow(CONFIG_A, 0, 0, 0);
const second = cnnWindow(CONFIG_A, 0, 0, 1);
const other = cnnWindow(CONFIG_A, 1, 0, 0);
assert.deepEqual(first.channels.map(channel => channel.sum), [-2, 3, 5]);
assert.equal(first.bias, -2);
assert.equal(first.value, 4);
assert.deepEqual(first.channels.map(channel => channel.weights), second.channels.map(channel => channel.weights));
assert.notDeepEqual(first.channels[0].input, second.channels[0].input);
assert.notDeepEqual(first.channels[0].weights, other.channels[0].weights);
assert.equal(second.bias, first.bias);
assert.deepEqual(cnnWindow(CONFIG_B, 0, 0, 0).channels[0].input, [0, 0, 0, 0, 1, 2, 0, 1, 2]);
""")


def test_cnn_follows_a_stripe_from_convolution_to_class_scores():
    check_model("cnn-convolution.html", "cnn-model", """
const vertical = networkForward("vertical"), horizontal = networkForward("horizontal");
assert.deepEqual(vertical.input[0], [0, 0, 1, 1, 0, 0]);
assert.equal(vertical.input.length, 6);
assert.deepEqual(stripeRowSums(stripePatch(vertical.input, 0, 0), STRIPE_KERNELS[0]), [-1, -2, -1]);
assert.deepEqual(vertical.conv[0], Array.from({length: 4}, () => [-4, -4, 4, 4]));
assert.deepEqual(vertical.conv[1], Array.from({length: 4}, () => [0, 0, 0, 0]));
assert.deepEqual(vertical.relu[0][0], [0, 0, 4, 4]);
assert.deepEqual(poolWindow(vertical.relu[0], 0, 1), [4, 4, 4, 4]);
assert.deepEqual(vertical.pool, [[[0, 4], [0, 4]], [[0, 0], [0, 0]]]);
assert.deepEqual(vertical.scores, [8, 0]);
assert.deepEqual(horizontal.scores, [0, 8]);
""")


def test_digit_network_matches_the_lecture_shapes_and_parameter_counts():
    check_model("cnn-convolution.html", "cnn-model", """
const layers = digitNetwork();
assert.deepEqual(layers.map(({input}) => input), [
  [32, 32, 1], [28, 28, 6], [14, 14, 6], [10, 10, 16], [5, 5, 16], [120], [84]
]);
assert.deepEqual(layers.map(({output}) => output), [
  [28, 28, 6], [14, 14, 6], [10, 10, 16], [5, 5, 16], [120], [84], [10]
]);
assert.equal(layers[4].weightsPerUnit, 400);
assert.deepEqual(layers.map(({parameters}) => parameters), [156, 0, 2416, 0, 48120, 10164, 850]);
""")
