# File: dapps/backend/src/controllers/urls.py
from django.urls import include, path
from . import CHUNK_voting

urlpatterns = [
  path('chunk_voting/', CHUNK_voting.chunk_voting, name='chunk_voting'),
]
# File: dapps/backend/src/controllers/urls.py
from django.urls import include, path
from . import CHUNK_voting
from . import CHUNK_voting_admin
from . import CHUNK_voting_admin_add_chunk

urlpatterns = [
  path('chunk_voting/', CHUNK_voting.chunk_voting, name='chunk_voting'),
  path('chunk_voting_admin/', CHUNK_voting_admin.chunk_voting_admin, name='chunk_voting_admin'),
  path('chunk_voting_admin_add_chunk/', CHUNK_voting_admin_add_chunk.chunk_voting_admin_add_chunk, name='chunk_voting_admin_add_chunk'),
]
# File: dapps/backend/src/controllers/urls.py
from django.urls import include, path
from . import CHUNK_voting
from . import CHUNK_voting_admin
from . import CHUNK_voting_admin_add_chunk

urlpatterns = [
  path('chunk_voting/', CHUNK_voting.chunk_voting, name='chunk_voting'),
  path('chunk_voting_admin/', CHUNK_voting_admin.chunk_voting_admin, name='chunk
       voting_admin'),
  path('chunk_voting_admin_add_chunk/', CHUNK_voting_admin
       add_chunk.chunk_voting_admin_add_chunk, name='chunk_voting_admin_add_chunk
       '),

       # File: dapps/backend/src/controllers/urls.py
from django.urls import
       path, include

       # File: dapps/backend/src/controllers/urls.py
from django.urls import
       path, include
       path('chunk_voting/', CHUNK_voting.chunk_voting, name='chunk_voting'),
       path('chunk_voting_admin/', CHUNK_voting_admin.chunk_voting_admin, name
            ='chunk_voting_admin'),
       path('chunk_voting_admin_add_chunk/', CHUNK_ 
            
from django.urls import include, path
from django.conf.urls import handler404, handler500

urlpatterns = [
    path('controllers/', include('dapps.backend.src.controllers.urls')),
]

handler404 = 'CHUNK.views.custom_page_not_found_view'
handler500 = 'CHUNK.views.custom_error_view'
handler403 = 'CHUNK.views.custom_permission_denied_view'
handler400 = 'CHUNK.views.custom_bad_request_view'
from django.urls import path
from chunk_app.src.controllers import chunk_voting

urlpatterns = [
  path('chunk_voting/', chunk_voting, name='chunk_voting'),
]
# File: urls.py
from django.urls import include, path
urlpatterns = [
    path('controllers/', include('src.controllers.urls'))
]
dapps/backend/src/controllers/CHUNK_voting.py
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def chunk_voting(request):
  """
  Handles chunk voting requests.

  Args:
    request: The HTTP request.

  Returns:
    An HttpResponse object.
  """


      # Get the vote from the request.
      vote = request.POST.get('vote')

      # Validate the vote.
      if vote not in ['yes', 'no']:
        return HttpResponse('Invalid vote.', status=400)

      # Save the vote.
      save_vote(vote)

      vote = models.CharField(max_length=3, choices=[('yes', 'Yes'), ('no', 'No')])

    vote = Vote(vote=vote)
    vote.save()

  # Return a success response.
  return HttpResponse('Vote saved successfully.', status=200)
