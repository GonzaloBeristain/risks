from rest_framework import serializers

class ExcludeDeletedListSerializer(serializers.ListSerializer):
    def to_representation(self, data):
        if hasattr(data, "filter"):
            data = data.filter(is_deleted=False)
        return super().to_representation(data)