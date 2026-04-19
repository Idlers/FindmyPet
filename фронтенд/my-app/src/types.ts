
export interface Pet {
  id: string;
  pet_name: string;
  age: string;
  gender: string;
  image: string;
  animal: string;
  description: string;
}

export interface LikedPet extends Pet {
  liked_at: string;
}

export interface Message {
  id: string;
  petId: string;
  text: string;
  sender: 'user' | 'pet';
  timestamp: string;
}