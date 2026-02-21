import { useState } from 'react';
import { useCart } from './CartContext';
import './Products.css';

const shoes = [
  { id: 1, name: 'Running Shoes', price: 99.99, image: 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400', category: 'Sports' },
  { id: 2, name: 'Casual Sneakers', price: 79.99, image: 'https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=400', category: 'Casual' },
  { id: 3, name: 'Formal Shoes', price: 149.99, image: 'https://images.unsplash.com/photo-1614252369475-531eba835eb1?w=400', category: 'Formal' },
  { id: 4, name: 'Boots', price: 129.99, image: 'https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=400', category: 'Boots' },
  { id: 5, name: 'Sandals', price: 49.99, image: 'https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=400', category: 'Sandals' },
  { id: 6, name: 'High Heels', price: 89.99, image: 'https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=400', category: 'Heels' },
  { id: 7, name: 'Basketball Shoes', price: 119.99, image: 'https://images.unsplash.com/photo-1549298916-b41d501d3772?w=400', category: 'Sports' },
  { id: 8, name: 'Flip Flops', price: 29.99, image: 'https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?w=400', category: 'Sandals' },
];

function Products() {
  const { addToCart } = useCart();
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');

  const categories = ['All', ...new Set(shoes.map(shoe => shoe.category))];

  const filteredShoes = shoes.filter(shoe => {
    const matchesSearch = shoe.name.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCategory = selectedCategory === 'All' || shoe.category === selectedCategory;
    return matchesSearch && matchesCategory;
  });

  return (
    <div className="products">
      <h2>Our Products</h2>
      <div className="filters">
        <input
          type="text"
          placeholder="Search shoes..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="search-input"
        />
        <select
          value={selectedCategory}
          onChange={(e) => setSelectedCategory(e.target.value)}
          className="category-select"
        >
          {categories.map(category => (
            <option key={category} value={category}>{category}</option>
          ))}
        </select>
      </div>
      <div className="shoe-grid">
        {filteredShoes.map(shoe => (
          <div key={shoe.id} className="shoe-item">
            <img src={shoe.image} alt={shoe.name} />
            <h4>{shoe.name}</h4>
            <p>${shoe.price}</p>
            <button onClick={() => addToCart(shoe)}>Add to Cart</button>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Products;