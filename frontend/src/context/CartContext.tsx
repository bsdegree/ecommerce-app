import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from 'react';
import toast from 'react-hot-toast';
import { cartApi } from '../services/api';
import type { Cart } from '../types';
import { useAuth } from './AuthContext';

interface CartContextType {
  cart: Cart | null;
  loading: boolean;
  addToCart: (productId: number, quantity?: number) => Promise<void>;
  updateQuantity: (itemId: number, quantity: number) => Promise<void>;
  removeItem: (itemId: number) => Promise<void>;
  clearCart: () => Promise<void>;
  refreshCart: () => Promise<void>;
}

const CartContext = createContext<CartContextType | null>(null);

export function CartProvider({ children }: { children: ReactNode }) {
  const { token } = useAuth();
  const [cart, setCart] = useState<Cart | null>(null);
  const [loading, setLoading] = useState(false);

  const refreshCart = useCallback(async () => {
    if (!token) {
      setCart(null);
      return;
    }
    try {
      setLoading(true);
      const res = await cartApi.get();
      setCart(res.data);
    } catch {
      setCart(null);
    } finally {
      setLoading(false);
    }
  }, [token]);

  useEffect(() => {
    refreshCart();
  }, [refreshCart]);

  const addToCart = async (productId: number, quantity = 1) => {
    await cartApi.add({ product_id: productId, quantity });
    toast.success('Added to cart!');
    await refreshCart();
  };

  const updateQuantity = async (itemId: number, quantity: number) => {
    await cartApi.update(itemId, { quantity });
    await refreshCart();
  };

  const removeItem = async (itemId: number) => {
    await cartApi.remove(itemId);
    toast.success('Item removed');
    await refreshCart();
  };

  const clearCart = async () => {
    await cartApi.clear();
    await refreshCart();
  };

  return (
    <CartContext.Provider value={{ cart, loading, addToCart, updateQuantity, removeItem, clearCart, refreshCart }}>
      {children}
    </CartContext.Provider>
  );
}

export function useCart() {
  const ctx = useContext(CartContext);
  if (!ctx) throw new Error('useCart must be used within CartProvider');
  return ctx;
}
