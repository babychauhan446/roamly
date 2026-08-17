from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
 __tablename__ = "users"

 id = Column(Integer, primary_key=True, index=True)
 name = Column(String, nullable=False)
 email = Column(String, unique=True, index=True, nullable=False)
 password = Column(String, nullable=False)
 role = Column(String, default="user")
 created_at = Column(DateTime, default=datetime.utcnow)

 # relationships
 gems = relationship("Gem", back_populates="user")
 bookmarks = relationship("Bookmark", back_populates="user")
 trips = relationship("Trip", back_populates="user")


class Destination(Base):
 __tablename__ = "destinations"

 id = Column(Integer, primary_key=True, index=True)
 name = Column(String, nullable=False)
 state = Column(String, nullable=False)
 description = Column(Text)
 image_url = Column(String)
 created_at = Column(DateTime, default=datetime.utcnow)

 # relationships
 gems = relationship("Gem", back_populates="destination")
 trips = relationship("Trip", back_populates="destination")


class Gem(Base):
 __tablename__ = "gems"

 id = Column(Integer, primary_key=True, index=True)
 user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
 destination_id = Column(Integer, ForeignKey("destinations.id"), nullable=False)
 title = Column(String, nullable=False)
 description = Column(Text)
 category = Column(String) # food, spiritual, nature, adventure
 photo_url = Column(String)
 created_at = Column(DateTime, default=datetime.utcnow)

 # relationships
 user = relationship("User", back_populates="gems")
 destination = relationship("Destination", back_populates="gems")
 bookmarks = relationship("Bookmark", back_populates="gem")


class Bookmark(Base):
 __tablename__ = "bookmarks"

 id = Column(Integer, primary_key=True, index=True)
 user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
 gem_id = Column(Integer, ForeignKey("gems.id"), nullable=False)
 created_at = Column(DateTime, default=datetime.utcnow)

 # relationships
 user = relationship("User", back_populates="bookmarks")
 gem = relationship("Gem", back_populates="bookmarks")


class Trip(Base):
 __tablename__ = "trips"

 id = Column(Integer, primary_key=True, index=True)
 user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
 destination_id = Column(Integer, ForeignKey("destinations.id"), nullable=False)
 travel_date = Column(String)
 created_at = Column(DateTime, default=datetime.utcnow)

 # relationships
 user = relationship("User", back_populates="trips")
 destination = relationship("Destination", back_populates="trips")

