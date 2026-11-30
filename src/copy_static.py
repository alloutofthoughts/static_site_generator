import os
import shutil

def copy_static(src: str, dst: str) -> None:
	#remove dst tree
	if not os.path.exists(dst):
		raise Exception(f"Error: path {dst} does not exist")
	
	shutil.rmtree(dst)
	os.mkdir(dst)
	if os.listdir(dst):
		raise Exception(f"Error: folder {dst} not empty")

	#copy src to dst
	if not os.path.exists(src):
		raise Exception(f"Error: path {src} does not exist")
	
	src_list: list = os.listdir(src)
	if not src_list:
		return
	
	for item in src_list:
		item_path: str = os.path.join(src, item)
		if os.path.isfile(item_path):
			copy_path: str = shutil.copy(item_path, dst)
			print(f"Copied file {copy_path} to {dst} folder")
			continue	
		else:
			if not os.path.isdir(item_path):
				raise Exception(f"Error: {item_path} is not a file or directory")
			dir_copy_path: str = os.path.join(dst, item)
			os.mkdir(dir_copy_path)
			if not os.path.exists(dir_copy_path):
				raise Exception(f"Error: failed to create {dir_copy_path}")
			print(f"Created directory {dir_copy_path}")
			copy_static(item_path, dir_copy_path)

	return
		 