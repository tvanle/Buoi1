from .models import Review
from django.db.models import Avg


class ReviewDAO:
    @staticmethod
    def create(customer_id, book_id, score, comment=''):
        review, created = Review.objects.update_or_create(
            customer_id=customer_id,
            book_id=book_id,
            defaults={'score': score, 'comment': comment}
        )
        return review

    @staticmethod
    def get_by_book(book_id):
        return Review.objects.filter(book_id=book_id, is_approved=True).order_by('-created_at')

    @staticmethod
    def get_average_score(book_id):
        result = Review.objects.filter(book_id=book_id, is_approved=True).aggregate(avg=Avg('score'))
        return result['avg'] or 0

    @staticmethod
    def delete(review_id):
        try:
            Review.objects.get(id=review_id).delete()
            return True
        except Review.DoesNotExist:
            return False
