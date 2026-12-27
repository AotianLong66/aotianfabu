extends Node
# APK wrapper only. The verified compiled launcher and game are embedded packs.
func _ready()->void:
	var embedded="res://shell.pck"
	var dest="user://launcher-v060.pck"
	var hash=FileAccess.get_sha256(embedded)
	if hash.is_empty():return failure("启动资源缺失")
	if not FileAccess.file_exists(dest) or FileAccess.get_sha256(dest)!=hash:
		var data=FileAccess.get_file_as_bytes(embedded)
		var f=FileAccess.open("user://launcher-v060.partial",FileAccess.WRITE)
		if not f:return failure("无法读取启动资源")
		f.store_buffer(data)
		f.flush()
		f.close()
		if DirAccess.rename_absolute(ProjectSettings.globalize_path("user://launcher-v060.partial"),ProjectSettings.globalize_path(dest))!=OK:return failure("启动资源保存失败")
	if not ProjectSettings.load_resource_pack(dest,true):return failure("启动资源加载失败")
	var scene=load("res://loader.tscn")
	if not scene is PackedScene:return failure("更新器场景加载失败")
	print("GODOT_OUTER_SHELL_LOADED")
	get_tree().call_deferred("change_scene_to_packed",scene)
func failure(text:String)->void:
	var label=Label.new()
	label.text=text
	label.position=Vector2(30,40)
	add_child(label)
