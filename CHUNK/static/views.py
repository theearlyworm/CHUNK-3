import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "backend/src"))

from models import Post

def get_all_posts():
  return Post.all()

from flask import Flask, render_template, request, jsonify, Response
from backend.src.utils import (
    get_all_data,
    get_data_by_id,
    get_data_by_name,
    get_data_by_type,
)
from models import Post

def get_all_posts():
  return Post.all()

from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def chunk_voting(request):
  # Get the vote from the request.
  vote = request.POST.get('vote')

  # Validate the vote.
  if vote not in ['yes', 'no']:
    return HttpResponse('Invalid vote.', status=400)

  # Save the vote.
  # Assuming save_vote is a function from models.py which is not shown in the provided script
  save_vote(vote) 

  # Return a success response.
  return HttpResponse('Vote saved successfully.', status=200)

def get_all_posts():
  return Post.all()
  
def get_all_data():
  return get_all_posts()
  
def get_data_by_id(id):
  return get_data_by_id(id)
  
def get_data_by_name(name):
  return get_data_by_name(name)
  
def get_data_by_type(type):
  return get_data_by_type(type)
  

app = Flask(__name__)
@app.route('/')
def index():
  return render_template('index.html')
  
@app.route('/posts')
def posts():
  posts = get_all_posts()
  return render_template('posts.html', posts=posts)
  
@app.route('/posts/<int:id>')
def post(id):
  post = get_data_by_id(id)
  return render_template('post.html', post=post)
  
@app.route('/posts/<string:name>')
def post_name(name):
  post = get_data_by_name(name)
  return render_template('post.html', post=post)
  
@app.route('/posts/<string:type>')
def post_type(type):
  post = get_data_by_type(type)
  return render_template('post.html', post=post)
  
@app.route('/posts/<int:id>/vote', methods=['POST'])
def post_vote(id):
  post = get_data_by_id(id)
  return jsonify(post)
  
@app.route('/posts/<string:name>/vote', methods=['POST'])
def post_vote_name(name):
  post = get_data_by_name(name)
  return jsonify(post)
  
@app.route('/posts/<string:type>/vote', methods=['POST'])
def post_vote_type(type):
  post = get_data_by_type(type)
  return jsonify(post)
  
@app.route('/posts/<int:id>/vote/<string:vote>', methods=['POST'])
def post_vote_id_vote(id, vote):
  post = get_data_by_id(id)
  return jsonify(post)
  
@app.route('/posts/<string
           :name>/vote/<string:vote>', methods=['POST'])
           
def post_vote_name_vote(name, vote):
           post = get_data_by_name(name)
           return jsonify(post)
           
@app.route('/posts/<string:type>/vote/<string:vote>', methods=['POST'])
           
def post_vote_type_vote(type, vote):
           post = get_data_by
           return jsonify(post)
           
@app.route('/posts/<int:id>/vote/<string:vote>', methods=['POST'])
           
def post_vote_id_vote(id, vote):
           post = get_data_by_id(id)
           return jsonify(post)
           
@app.route('/posts/<string:name>/vote/<string:vote>', methods=['POST'])
           
def post_vote_name_vote(name, vote):
           post = get_data_by_name(name)
           return jsonify(post)
           
@app.route('/posts/<string:type>/vote/<string:vote>', methods=['POST'])
           
def post_vote_type_vote(type, vote):
           post = get_data_by_type(type)
           return jsonify(post)  
           
if __name__ == '__main__':
  app.run(debug=True)
        