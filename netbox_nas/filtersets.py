import django_filters
from django.db.models import Q
from netbox.filtersets import NetBoxModelFilterSet
from tenancy.models import Tenant
from dcim.models import Device
from .models import NASCluster, NASVolume, NASShare, NASMount, NASVolumeSecurityStyleChoices

class NASFilterSet(NetBoxModelFilterSet):
    def search(self, queryset, name, value):
        return queryset.filter(Q(description__icontains=value))

class NASClusterFilterSet(NASFilterSet):
    name = django_filters.CharFilter(
        lookup_expr = "icontains",
        label = "Name"
    )
    class Meta:
        model = NASCluster
        fields = ('id', 'name', 'tenant', 'tag', 'devices')

class NASVolumeFilterSet(NASFilterSet):
    name = django_filters.CharFilter(
        lookup_expr = "icontains",
        label = "Name"
    )
    local_directory = django_filters.CharFilter(
        lookup_expr = "icontains",
        label = "Local Directory"
    )
    owner = django_filters.CharFilter(
        lookup_expr = "icontains",
        label = "Owner"
    )
    group = django_filters.CharFilter(
        lookup_expr = "icontains",
        label = "Group"
    )
    class Meta:
        model = NASVolume
        fields = ('id', 'nas_cluster', 'name', 'local_directory', 'owner', 'group', 'security_style', 'tenant', 'tag')

class NASShareFilterSet(NASFilterSet):
    name = django_filters.CharFilter(
        lookup_expr = "icontains",
        label = "Name"
    )
    class Meta:
        model = NASShare
        fields = ('id', 'nas_volume', 'name', 'type', 'access_level', 'access_prefixes', 'access_ips', 'tenant', 'tag')

class NASMountFilterSet(NASFilterSet):
    name = django_filters.CharFilter(
        lookup_expr = "icontains",
        label = "Name"
    )
    local_directory = django_filters.CharFilter(
        lookup_expr = "icontains",
        label = "Local Directory"
    )
    class Meta:
        model = NASMount
        fields = ('id', 'nas_share', 'devices', 'virtual_machines', 'local_directory', 'tenant', 'tag')
