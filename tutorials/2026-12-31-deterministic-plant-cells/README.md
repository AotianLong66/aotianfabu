# Repeatable vegetation across world cells in Godot 4

**Aotian technical note · 2026-12-31** · English / 繁體中文

When a player explores a large procedural world, generating every plant in advance is unnecessary. The key is to make each cell independent: its coordinates and the world's seed determine the plants instead of the order in which the player visits cells.

This tutorial is a small, executable demonstration using the **free five-species Aotian Procedural Nature demo**, not a change to the live AI Jianghu server.

## 1. Run the demo

Download the free demo ZIP (not the paid ZIP) from the [product page](https://aotianlong.itch.io/aotian-procedural-nature). Extract it and open `project.godot` with Godot 4.6 or later. F5 opens the gallery; R generates a new seed. The demo exposes `demo_plants.gd` with `make(species, seed)` returning an ArrayMesh of five species (daisy, clover, fern, sedge, broadleaf).

## 2. Generate a cell from a stable seed

Save the following original example in the extracted demo directory as `test_cells.gd`. It derives a separate seed for each integer world cell, chooses a species and creates its geometry. Reversing the traversal order must not change the returned species or vertex positions.

```gdscript
extends SceneTree

const Plants = preload("res://demo_plants.gd")
const MOD: int = 2147483647
const WORLD: int = 20261229

func cell_seed(world_seed: int, cell: Vector2i) -> int:
	var h := posmod(world_seed, MOD)
	h = posmod(h * 48271 + posmod(cell.x, MOD), MOD)
	h = posmod(h * 48271 + posmod(cell.y, MOD), MOD)
	return h

func sample_cell(cell: Vector2i) -> Dictionary:
	var seed_value := cell_seed(WORLD, cell)
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_value
	var species := rng.randi_range(0, Plants.NAMES.size() - 1)
	var mesh := Plants.new().make(species, rng.randi())
	return {"species": species, "vertices": mesh.surface_get_arrays(0)[Mesh.ARRAY_VERTEX]}

func _initialize() -> void:
	var cells: Array[Vector2i] = [Vector2i(1, 1), Vector2i(1000, 1000), Vector2i(5000, 5000), Vector2i(-1, -1)]
	var first := {}
	for p in cells:
		first[p] = sample_cell(p)
	cells.reverse()
	for p in cells:
		assert(first[p] == sample_cell(p))
		var seed_value := cell_seed(WORLD, p)
		assert(seed_value != cell_seed(WORLD + 1, p))
		print("PASS %s seed=%d species=%s vertices=%d" % [p, seed_value, Plants.NAMES[first[p].species], first[p].vertices.size()])
	quit()
```

Run from the demo folder:

```sh
godot --headless --path . --script res://test_cells.gd
```

On Linux with Godot 4.8 stable, the actual result was:

```text
PASS (-1, -1) seed=1985358487 species=clover vertices=984
PASS (5000, 5000) seed=79283112 species=daisy vertices=936
PASS (1000, 1000) seed=2033678759 species=sedge vertices=795
PASS (1, 1) seed=1985455031 species=broadleaf vertices=819
```

Four cells matched their original mesh vertices after reversing visit order. The test also confirmed their cell seeds change when the world seed increases by one. These are vertex counts from the actual meshes, not polygon counts or a frame-rate benchmark.

## 3. What to save in a multiplayer game

Persist a world seed and a generator version, and derive the immutable starting vegetation from those values and absolute cell coordinates. Keep player-made changes (harvested plants, placed objects) as separate authoritative server records for the affected cells. Make the camera or streaming window decide which cells to load, not how the cells look.

The simple modulo mixer above can collide; it is an introductory example, not a globally unique cell ID or cryptographic generator. A production world should keep the full coordinates as keys, use a well-tested stable seed mixer, separate random streams for each feature, pin the generator and engine behavior, and test the same seeds across client platforms before allowing multiplayer. Use instancing and distance-based geometry for performance. The example does not implement streaming, server networking, persistence, or demonstrate mobile FPS.

## 繁體中文

我們在做大型世界時，不應把所有花草的頂點全存一份。每格獨立地使用「世界種子 + 格子座標」計算種子，玩家從不同方向走到同一格，結果仍相同。上面實測把 (1,1)、(1000,1000)、(5000,5000)、(-1,-1) 的生成順序倒過來，四格的植物種類與頂點完全一致。世界種子增加 1 時，四格種子都會改變。

聯機存檔只需保留世界種子、生成器版本，以及伺服器上玩家對自然物造成的變更紀錄。格子座標本身不能由短種子替代，因為不同座標的種子可能碰撞。這是可復現性的入門測試，不是完整聯機或手機效能測試。

## Download / 下載

- [Free five-species demo and full pack ($4.99) on itch.io](https://aotianlong.itch.io/aotian-procedural-nature?utm_source=github&utm_medium=tutorial&utm_campaign=deterministic_cells)
- [Full pack on Gumroad ($4.99)](https://zestful060.gumroad.com/l/aotian-procedural-nature?utm_source=github&utm_medium=tutorial&utm_campaign=deterministic_cells)
- [AotianBook assets and tools](https://aotianbook.pages.dev/assets-tools/)

The paid pack includes 36 plants and 11 trees. The free demo includes only five species. The code and demonstration were prepared with AI assistance under Aotian Long's direction; the standalone example above may be used and modified in your own project. The asset packages retain their separate license terms. This tutorial's current test is headless Godot 4.8 Linux; no rendering or device performance claim is made.
