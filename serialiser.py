class AuthorSerializer(serializers.ModelSerializer):
    book_count = serializers.SerializerMethodField()
    latest_book_title = serializers.SerializerMethodField()

    class Meta:
        model = Author
        fields = ['full_name', 'email', 'book_count', 'latest_book_title']

    def get_book_count(self, obj):
        return obj.book_set.count()

    def get_latest_book_title(self, obj):
        latest = obj.book_set.order_by('-published_date').first()
        return latest.title if latest else None
