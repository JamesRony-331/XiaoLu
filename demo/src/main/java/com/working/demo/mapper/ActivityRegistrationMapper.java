package com.working.demo.mapper;

import com.working.demo.entity.po.ActivityRegistrationPO;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

@Mapper
public interface ActivityRegistrationMapper {

    ActivityRegistrationPO selectByUserIdAndActivityId(@Param("userId") Integer userId,
                                                       @Param("activityId") String activityId);

    List<ActivityRegistrationPO> selectListByUserId(@Param("userId") Integer userId);

    int insert(ActivityRegistrationPO registration);

    int updateToRegistered(ActivityRegistrationPO registration);

    int cancelByUserIdAndActivityId(@Param("userId") Integer userId,
                                    @Param("activityId") String activityId);
}
