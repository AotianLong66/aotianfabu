extends Node
# Only the already-exported client pack is embedded. No server source or secrets.
func _ready()->void:
	var data=FileAccess.get_file_as_bytes("res://client.pck")
	if data.is_empty():return show_failure("游戏资源包缺失")
	var file=FileAccess.open("user://client.pck",FileAccess.WRITE)
	if file==null:return show_failure("无法读取本地游戏资源")
	file.store_buffer(data)
	file.close()
	if not ProjectSettings.load_resource_pack("user://client.pck",true):return show_failure("游戏资源包加载失败")
	var scene=load("res://main.tscn")
	if not scene is PackedScene:return show_failure("游戏场景加载失败")
	print("GODOT_PACK_LOADED")
	get_tree().call_deferred("change_scene_to_packed",scene)
func show_failure(text:String)->void:
	var label=Label.new()
	label.text=text
	label.position=Vector2(30,40)
	add_child(label)
