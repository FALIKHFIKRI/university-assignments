package SocialMedia;
import java.util.Scanner;
import java.time.Instant;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;

class User{
	private String name,username,password,email;
    private List<Post> posts;
    private List<User> following;
    private List<Message> messages;
	
	public User(){}
	
	public User(String name,String username,String password,String email) {
		this.name=name;
		this.username=name;
		this.password=password;
		this.email=email;
        this.posts = new ArrayList<>();
        this.following = new ArrayList<>();
        this.messages = new ArrayList<>();
	}
	
    public void follow(User user) {
        if (!following.contains(user)) {
            following.add(user);
        }
    }

    public void unfollow(User user) {
        following.remove(user);
    }

    public void addPost(Post post) {
        posts.add(post);
    }

    public void deletePost(Post post) {
        posts.remove(post);
    }
    
    public void sendMessage(User recipient, String content) {
        Message message = new Message(this, recipient, content);
        messages.add(message);
        recipient.receiveMessage(message);
    }

    public void receiveMessage(Message message) {
        messages.add(message);
    }
	
	public String getName() {
		return name;
	}
}

class Post{
	private User authorPost;
	private String post;
    private Date datetime;
    private List<Comment> comments;
    private List<Like> likes;
	
    public Post(User authorPost, String post) {
        this.authorPost = authorPost;
        this.post = post;
        this.datetime = Date.from(Instant.now());
        this.comments = new ArrayList<>();
        this.likes = new ArrayList<>();
    }
    
    public void addComment(Comment comment) {
        comments.add(comment);
    }

    public void deleteComment(Comment comment) {
        comments.remove(comment);
    }

    public void addLike(Like like) {
        likes.add(like);
    }

    public void unlike(Like like) {
        likes.remove(like);
    }
}

class Comment{
	private User authorComment;
	private Post post;
	private Date date;
	private String content;
	
    public Comment(User author, String content,Post post) {
        this.authorComment = author;
        this.content = content;
        this.date = Date.from(Instant.now());
        this.post = post;
    }
}

class Like{
	private User user;
	private Post post;
	
    public Like(User user, Post post) {
        this.user = user;
        this.post = post;
    }
}

class Message{
    private User sender;
    private User recipient;
    private String content;
    private Date datetime;

    public Message(User sender, User recipient, String content) {
        this.sender = sender;
        this.recipient = recipient;
        this.content = content;
        this.datetime = Date.from(Instant.now());
    }
    
}

public class SocMedPlatform {
	public static void main(String[] args) {
		User user1=new User("Bobby","bobbytarantula","joemumma","mummajoe@yahoo");
		User user2=new User("Biden","bidenjoe69","imjoe","joey420@gmail");
		User user3=new User("Boy","newBoy","oldBoi","boiii@boi");

        // User1 follows User2 and User3
        user1.follow(user2);
        user1.follow(user3);

        // User2 creates a post
        Post post1 = new Post(user2, "Hello, world!");
        user2.addPost(post1);

        // User1 likes post1
        Like like1 = new Like(user1, post1);
        post1.addLike(like1);

        // User3 comments on post1
        Comment comment1 = new Comment(user3, "Nice post!", post1);
        post1.addComment(comment1);

        // User1 sends a private message to User2
        user1.sendMessage(user2, "Hey Joe");

        // User1 unfollows User2
        user1.unfollow(user2);

        // User2 deletes post1
        user2.deletePost(post1);

        // User3 unlikes post1
        post1.unlike(like1);
        
        // User3 deletes the comment on post1
        post1.deleteComment(comment1);
    }	
}

