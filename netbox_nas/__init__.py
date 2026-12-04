from netbox.plugins import PluginConfig

class NetBoxNASConfig(PluginConfig):
    name = 'netbox_nas'
    verbose_name = 'NetBox NAS'
    description = 'Add NAS entities to NetBox'
    version = '1.0.5'
    base_url = 'nas'
    min_version = '4.5.5'

config = NetBoxNASConfig
