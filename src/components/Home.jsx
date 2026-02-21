import './Home.css';

function Home() {
  return (
    <div className="home">
      <section className="hero">
        <h2>Welcome to Shoe Shop</h2>
        <p>Find the perfect pair of shoes for every occasion.</p>
        <button>Shop Now</button>
      </section>
      <section className="featured">
        <h3>Featured Shoes</h3>
        <div className="shoe-grid">
          <div className="shoe-item">
            <img src="https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400" alt="Running Shoes" />
            <h4>Running Shoes</h4>
            <p>$99.99</p>
          </div>
          <div className="shoe-item">
            <img src="https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=400" alt="Casual Sneakers" />
            <h4>Casual Sneakers</h4>
            <p>$79.99</p>
          </div>
          <div className="shoe-item">
            <img src="https://images.unsplash.com/photo-1614252369475-531eba835eb1?w=400" alt="Formal Shoes" />
            <h4>Formal Shoes</h4>
            <p>$149.99</p>
          </div>
        </div>
      </section>
    </div>
  );
}

export default Home;