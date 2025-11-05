from importlib import import_module

def load_plugins(plugin_names):
    loaded = []
    for name in plugin_names:
        module_name = f"scanner.plugins.{name}_check"
        try:
            module = import_module(module_name)
            plugin_class = getattr(module, "Plugin")
            loaded.append(plugin_class())
        except Exception as e:
            print(f"Failed to load plugin {name}: {e}")
    return loaded