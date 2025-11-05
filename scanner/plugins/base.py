class PluginBase:
    name = "BasePlugin"
    description = "Base plugin interface"

    def run(self, target):
        raise NotImplementedError