package com.working.demo.mapper;

import com.working.demo.entity.po.UserPO;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

@Mapper
public interface UserMapper {

    UserPO selectByPhone(@Param("phone") String phone);

    UserPO selectById(@Param("id") Integer id);

    int insert(UserPO user);
}
